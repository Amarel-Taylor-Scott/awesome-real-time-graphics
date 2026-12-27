"""Offline checks of the import map. No external module or footage needed."""
import base64
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

SCRIPT = Path(__file__).resolve().parents[1] / 'scripts' / 'export.py'
spec = importlib.util.spec_from_file_location('viewer_export', SCRIPT)
viewer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(viewer)


class LocalModules(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.vendor = Path(folder.name)
        (self.vendor / 'LICENSE').write_text('Notice © <author>', encoding='utf-8')
        (self.vendor / 'OrbitControls.js').write_text("import 'three'")

    def make_pair(self, suffix):
        target = './three.core' + suffix
        script = f'import "{target}"\nexport * from \'{target}\''
        (self.vendor / ('three.module' + suffix)).write_text(script)
        (self.vendor / ('three.core' + suffix)).write_text('selected ' + suffix)

    def read(self, controls=True):
        block = viewer.inline(self.vendor, controls)
        self.assertIn('Notice © &lt;author&gt;', block)
        text = block.split('<script type="importmap">')[1].split('</script>')[0]
        sources = {}
        for name, uri in json.loads(text)['imports'].items():
            prefix, encoded = uri.split(',', 1)
            self.assertEqual(prefix, 'data:text/javascript;base64')
            sources[name] = base64.b64decode(encoded, validate=True).decode()
        return sources

    def test_plain_and_minified_pairs_rewrite_import_and_reexport(self):
        for suffix in ('.js', '.min.js'):
            with self.subTest(suffix=suffix):
                self.make_pair(suffix)
                data = self.read()
                self.assertEqual(data['orbit'], "import 'three'")
                self.assertEqual(data['three-local-core'], 'selected ' + suffix)
                self.assertEqual(data['three'].count('three-local-core'), 2)
                self.assertNotIn('./three.core', data['three'])

    def test_minified_pair_has_priority(self):
        self.make_pair('.min.js')
        self.make_pair('.js')
        self.assertEqual(self.read()['three-local-core'], 'selected .min.js')

    def test_incomplete_minified_pair_falls_back_to_complete_plain_pair(self):
        self.make_pair('.js')
        (self.vendor / 'three.module.min.js').write_text('unused')
        self.assertEqual(self.read()['three-local-core'], 'selected .js')

    def test_mixed_pair_rejected(self):
        self.make_pair('.js')
        (self.vendor / 'three.core.js').rename(self.vendor / 'three.core.min.js')
        with self.assertRaisesRegex(FileNotFoundError, 'complete Three.js pair'):
            self.read()

    def test_wrong_relative_reference_rejected(self):
        self.make_pair('.js')
        (self.vendor / 'three.module.js').write_text("import './three.core.min.js'")
        with self.assertRaisesRegex(ValueError, 'must import'):
            self.read()

    def test_optional_orbit_controls(self):
        self.make_pair('.js')
        (self.vendor / 'OrbitControls.js').unlink()
        self.assertNotIn('orbit', self.read(controls=False))
        with self.assertRaises(FileNotFoundError):
            self.read()

    def test_license_required(self):
        self.make_pair('.js')
        (self.vendor / 'LICENSE').unlink()
        with self.assertRaises(FileNotFoundError):
            self.read()

    def test_missing_vendor_does_not_consume_output_directory(self):
        measurement = dict(status='relative-3d', geometry=True, thresholds={},
                           analysis_size=[320, 180], focal_px=200)
        (self.vendor / 'measurement.json').write_text(json.dumps(measurement))
        out = self.vendor / 'study'
        with patch.object(viewer, 'geometry'), patch.object(viewer, 'controls'), \
                patch.object(viewer, 'project_check'), self.assertRaises(FileNotFoundError):
            viewer.export(self.vendor, self.vendor, 'Test', out)
        self.assertFalse(out.exists())
