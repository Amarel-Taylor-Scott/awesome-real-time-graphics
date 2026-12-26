# Unity

Study a playable sample together with its rendering pipeline. Check the editor version, supported graphics pipeline, sample content license and project status first. Some examples are older technical references.

| Source | What to study |
|---|---|
| [Boat Attack](https://github.com/Unity-Technologies/BoatAttack) | Look for tradeoffs between water shading, boat motion and shoreline detail in a Universal Render Pipeline project. |
| [Crest](https://github.com/wave-harmonic/crest) | Follow the connection between the ocean surface and a buoyant object. Check the package and pipeline supported by the exact branch. |
| [Megacity Metro](https://github.com/Unity-Technologies/megacity-metro) | Separate the visible city, moving entities and networked simulation. Identify what a distant observer needs to receive. |
| [Entity Component System samples](https://github.com/Unity-Technologies/EntityComponentSystemSamples) | Trace component updates and jobs in a small example before examining the city. |
| [Graphics](https://github.com/Unity-Technologies/Graphics) | Find which pass renders depth, transparent material, shadows and post-processing. |
| [Addressables](https://docs.unity3d.com/Manual/com.unity.addressables.html) | Inspect when large assets become resident and when references can be released. |

## Small experiment

Move a boat across a wave at three speeds. Capture the hull from water level and from above. Compare its physical waterline with the displaced, shaded surface. If they drift apart at speed, check how often each side samples the wave field.

[Water and sky](../systems/water-sky.md) · [Physics](../systems/physics-navigation.md) · [Profiling](../systems/quality-profiling.md) · [Home](../README.md)
