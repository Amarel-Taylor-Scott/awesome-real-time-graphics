# Seven reusable workflows

Use a skill as a short field guide or copy its complete folder into a compatible local skills directory after review. Each script runs from its own skill folder. The scripts work with explicit local inputs. The discovery script only constructs queries. No task schedules, account access or link submissions are included.

| Goal | Guide | What it produces |
| --- | --- | --- |
| Find more projects | [Discover trends](discover-project-trends/SKILL.md) | Time windows, multilingual terms and clickable searches |
| Check exact files | [Archive evidence](archive-project-evidence/SKILL.md) | SHA-256, bytes and static dependency clues |
| Tell a real fork from a sync | [Compare forks](compare-project-forks/SKILL.md) | Merge bases, divergence and changed paths |
| Locate an effect | [Trace systems](trace-project-systems/SKILL.md) | A bounded list of source files, lines and possible rendering stages |
| Tune an effect | [Test a lesson](test-project-lessons/SKILL.md) | Bounded search proposals and a paired trial decision |
| Recover a move | [Video reference to Three.js](video-reference-to-threejs/SKILL.md) | Measured image motion, and a glTF camera and optional viewer if depth checks pass |
| Pick a renderer | [Compare backends](compare-render-backends/SKILL.md) | Pixel errors, per-launch timing and memory statistics |

## Dependencies

Use Python 3.11 or later. The fork script also needs Git with both histories available locally. Comparing frames uses Pillow and NumPy. The camera workflow uses NumPy, OpenCV, FFmpeg and ffprobe. Building its optional offline viewer needs trusted local Three.js modules and the original license. No third-party scripts are installed automatically.

## First experiment

From the repository root, with Pillow and NumPy available, run the following commands.

```sh
python3 skills/compare-render-backends/scripts/compare_frames.py \
  studies/images/small-gpu.png studies/images/soft.png --tolerance 3
python3 skills/compare-render-backends/scripts/compare_frames.py \
  studies/images/small-gpu.png studies/images/fallback-check.png --tolerance 3
```

The mean absolute error should drop from about 38.59 to 0.68 levels. [Inspect the images](../studies/softpipe.md) to understand why.

[Home](../README.md) · [More research examples](../research/README.md)
