# Three.js

Start with a one-file scene whose behavior you can change. Read the output pass, follow the textures back to their producers and separate the movement of the camera from movement of the world.

| Project | What to study | Try it |
|---|---|---|
| [KOMOREBI](https://github.com/Leonxlnx/komorebi) | Tree reflections, road scale and vehicle speed | Change the camera during a turn. Watch the reflected treeline move across the car. |
| [Rainline](https://github.com/ammosu/rainline) | Rain on the windscreen and road surface | [Start a stage](https://ammosu.github.io/rainline/) and compare what the wiper clears with what remains on the road. |
| [Bottle Sea](https://github.com/StarKnightt/bottle-sea) | Waterfall layers and an authored camera path | [Start the flight](https://starknightt.github.io/bottle-sea/) and look at how the falling water reads from several heights. |
| [The Golden Line](https://github.com/StarKnightt/golden-line) | A sense of speed through foreground parallax | Switch between exterior and passenger views and track one nearby object. |
| [DUSTLINE](https://github.com/will-decker/dustline) | Vehicle response on uneven ground | Compare a slow approach and an oblique approach to a rock. |

## Small experiment

Build a section of wet road in an original scene. Begin with a static environment. Add a local reflection probe, then restrict its update frequency. Compare the light edge at the car door during a turn. Log the maximum age of a reflection and time per frame. Repeat in a browser with a different graphics backend.

[Games](../worlds/games.md) · [Scenes](../worlds/scenes.md) · [Browser tools](../systems/browser-rendering.md) · [Rendering tests](../studies/routes.md) · [Home](../README.md)
