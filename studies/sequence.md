# Finish a long render in short sections

A 30-second winter animation was encoded in ten sections on a shared Core i7-11700 on 26 December 2026 UTC. Each section held 72 frames of 1920 × 1080 video, with two temporal samples per frame. Five Mesa LLVMpipe worker threads were requested. The 720 frames ran at 24 frames per second on playback.

The ten render and encode processes took **1,675.28 seconds in total**, about 27 minutes 55 seconds. Peak sampled proportional memory across the process trees was 1,663.48 MiB. This sum excludes waiting between launches, joining the sections, sound and final checks.

## How to resume safely

1. Fingerprint the settings, shader sources, prepared textures, driver choice and encoder version. Put a changed configuration in a fresh directory.
2. Assign each section an absolute start frame and length. Derive animation time from the absolute frame. For a simulation, restore a verified state checkpoint before drawing instead of restarting the dynamics at every cut.
3. Write each section to a temporary file. Inspect the stream dimensions, cadence, color space, duration and number of frames. Save the checksum before marking it complete. Recheck both the receipt and the media when resuming.
4. Join compatible streams in frame order. Decode the entire result, including section boundaries. Check audio length independently.

## Motion check

The test decoded all 720 video frames and compared grayscale images scaled to 480 pixels wide. No adjacent pair was identical. The mean absolute grayscale change at the loop boundary was 2.36 code values, between the typical adjacent change of 2.08 and a maximum of 2.78. This check can catch a repeated frame. Review the full-size loop as well.

[Section timings, memory and digests](../data/segments.json) · [Study index](README.md)
