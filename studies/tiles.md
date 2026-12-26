# How much memory does a moving crop need?

For a production team panning across large plates, a small decoded tile cache can avoid repeatedly decompressing the same area. In this test 4 MiB was enough to capture all the reuse seen at 12 MiB. At 1 MiB almost every tile was evicted before it was needed again.

## The measured sequence

On 26 December 2026 UTC, four 3840 × 2160 images were stored as a pyramid of 256-pixel tiles, each compressed independently with Zstandard at level 3. The player requested 168 windows of 640 × 360 pixels at three detail levels. It retained decoded tiles with a least-recently-used policy. Two passes produced the same byte counts and identical decoded hashes at every cache size.

| Decoded tile budget | Compressed bytes requested by the reader | Tiles decompressed | Reuses |
| ---: | ---: | ---: | ---: |
| 0 MiB | 142.33 MiB | 1,316 | 0 |
| 1 MiB | 140.79 MiB | 1,300 | 16 |
| 4 MiB | 38.35 MiB | 356 | 960 |
| 12 MiB | 38.35 MiB | 356 | 960 |

The physical read counter for the test process stayed at zero. The operating system already had the data available. The figures describe compressed payload requested by the application. They exclude read-ahead, headers and other process traffic. A cold storage device, another travel speed or a large camera cut could change the result.

## Repeat on a different scene

Save the same camera path for every run. Count requested tile bytes, cache hits, physical reads and decoded image hashes independently. Check a turn, a reverse pan and a jump to a different region before choosing the smallest useful budget.

[Two measured passes](../data/tile-cache.csv) · [Tile settings and verification](../data/tiles.json) · [Study index](README.md)
