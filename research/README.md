# How to find more

Start with a visible property. A low shot beneath a breaking wave, a wet road that reflects a passing car or a wheel that follows a rut leads to sharper questions than a search for realism alone.

## Search from the effect to the implementation

| Effect | Public search terms | Useful code terms |
| --- | --- | --- |
| Car paint in a forest | forest driving one HTML, rally WebGPU offline | CubeCamera, PMREM, clearcoat, suspensionRay |
| Water breaking over stone | procedural waterfall, shallow water solver WebGL | curl noise, screen space fluid, PBF, foam lifetime |
| Rain around a neon station | Tokyo platform WebGPU, night alley Three.js | reflection probe, puddle roughness, temporal history |
| Tall mountains at speed | glider terrain, ridge flight browser | clipmap, quadtree, origin rebasing |
| Fully portable scene | standalone, offline, single HTML, no external assets | viteSingleFile, SINGLE_FILE, data URI, KTX2 |
| Small demos | 4k intro, js13k, browser sizecoding | shader minifier, procedural textures, SDF |
| Render without a GPU | CPU rasterization, software Vulkan, WebGL virtual machine | llvmpipe, lavapipe, WARP, VirGL, Venus, Zink |
| Render beyond RAM | out of core, sparse texture, tiled OpenEXR | tile cache, mip bias, persistent staging buffer |

Find the original developer through a demo’s credits and source links. Treat third-party reposts as leads only. Keep the live URL, source tree, release and exact tested bytes separate. Check public GitHub releases, forks, Pages and gists. Broaden to GitLab, Codeberg, the Three.js forum, CodePen, ShaderToy, Observable and WebGPU showcases. Look at js13kGames, Ludum Dare, itch.io, Global Game Jam, Devpost, Pouët and Demozoo for builds with a precise size limit.

Look for public demonstrations on Hacker News, Reddit, Bluesky, Mastodon, X, Bilibili and YouTube. A popular post can identify a technique without providing downloadable code. Record the platform, time and visible count. One cumulative count cannot establish growth.

[Generate searches](../skills/discover-project-trends/SKILL.md) with native-language terms from the [phrase list](../skills/discover-project-trends/references/locales.json). Repeat at least one query without a model name. A recent push can concern a README or hosting change. Compare files before describing a project as new.

## Keep the evidence useful

- **A** means a specific HTML file rendered a working scene and responded to input in a clean isolated offline browser. Cache was disabled and all other requests were blocked.
- **B** means a single HTML entry point needs a CDN or separate resources.
- **C** means the project has a documented path to creating a portable file.
- **D** means the project has multiple files.
- **E** covers an untested claim or footage.

Assign one label per artifact. Verify a locally built export independently. Keep a record of failures. Use a read-only disposable environment, verify licensing, respect site limits and avoid private sources. Never let project code run against a normal browser profile. Test input after the loading screen.

Start the next scan 48 hours before the last successful checkpoint. Preserve failed intervals. Revisit authors and forks weekly and compare dated snapshots. Promote an item again only when the build, code, licensing or visible behavior materially changed.

[Five fork examples](forks.md) · [Working files](../worlds/README.md) · [Home](../README.md)
