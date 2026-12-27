"""Verify the math and recorded evidence. Does not launch a browser."""
import csv
import hashlib
import json
from math import isclose
from pathlib import Path

import pace


def check():
    root = Path(__file__).resolve().parent
    report = json.loads((root / 'evidence.json').read_text())
    page = (root / 'index.html').read_bytes()
    assert len(page) == report['bytes']
    assert hashlib.sha256(page).hexdigest() == report['sha256']
    assert len(report['controls']) == 7
    assert all(t['repeated_frame_matches'] and t['distinct_images'] >= 2
               for t in report['controls'])
    assert report['other_requests'] == report['script_errors'] == 0
    assert report['largest_coordinate_delta'] < 1e-7
    assert report['rows'] == pace.COUNT == 240
    with (root / 'stats.csv').open(newline='') as file:
        rows = list(csv.DictReader(file))
    cases = {(item['path'], int(item['lookup_divisions'])) for item in rows}
    assert len(rows) == 10 and cases == {
        (name, n) for name in ('bend', 'straight') for n in (0, 32, 200, 1024, 4096)
    }
    ratios = {}
    for item in rows:
        name = item['path']
        controls = pace.BENDS if name == 'bend' else pace.LINE
        n = int(item['lookup_divisions'])
        positions = pace.sample(controls, n)
        assert len(positions) == int(item['positions']) == pace.COUNT
        assert positions[0] == controls[0] and positions[-1] == controls[-1]
        result = pace.stats(positions)
        for actual, field in zip(result, ('mean_step', 'min_step', 'max_step',
                                         'cv', 'max_over_min')):
            assert isclose(actual, float(item[field]), rel_tol=0, abs_tol=1e-8)
        ratios[name, n] = result[-1]
        if name == 'straight':
            assert result[3] < 1e-10
    assert ratios['bend', 4096] < ratios['bend', 0]


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run with assertions enabled.')
    check()
    print('Ten path comparisons and the stored browser evidence passed.')
