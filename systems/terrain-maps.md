# Terrain & maps

[All systems](README.md) · [Workflows](workflows.md) · [Comparisons](comparisons.md)

| Project | What to try |
|---|---|
| [CesiumJS](https://github.com/CesiumGS/cesium) · [Read](https://github.com/CesiumGS/cesium/blob/main/README.md) | Use a globe as a spatial reference for a flyover. Record camera heights, scale and which terrain tiles are visible. |
| [3D Tiles](https://github.com/CesiumGS/3d-tiles) · [Read](https://github.com/CesiumGS/3d-tiles/blob/main/README.md) | A spatial hierarchy for large scenes. Test screen-space error thresholds on a flight from skyline to curb. |
| [3D Tiles Tools](https://github.com/CesiumGS/3d-tiles-tools) · [Read](https://github.com/CesiumGS/3d-tiles-tools/blob/main/README.md) | Inspect and process a tileset before deployment. Check its bounds, nested content and total payload. |
| [3D Tiles Renderer JS](https://github.com/NASA-AMMOS/3DTilesRendererJS) · [Read](https://github.com/NASA-AMMOS/3DTilesRendererJS/blob/master/README.md) | Stream spatial content into Three.js, Babylon.js or PlayCanvas. Compare requests per frame on the same route. |
| [MapLibre GL JS](https://github.com/maplibre/maplibre-gl-js) · [Read](https://github.com/maplibre/maplibre-gl-js/blob/main/README.md) | Render map layers in a browser. Align an original 3D street scene to the map and inspect local origin drift. |
| [deck.gl](https://github.com/visgl/deck.gl) · [Read](https://github.com/visgl/deck.gl/blob/master/README.md) | Render many geospatial features. Compare individual objects against instanced points and paths for moving traffic. |
| [PMTiles](https://github.com/protomaps/PMTiles) · [Read](https://github.com/protomaps/PMTiles/blob/main/README.md) | Serve a tiled dataset from a single archive. A remote archive needs byte-range support and remains separate from the HTML. |
| [geotiff.js](https://github.com/geotiffjs/geotiff.js) · [Read](https://github.com/geotiffjs/geotiff.js/blob/master/README.md) | Read terrain and raster metadata in JavaScript. Request a small window and verify the elevation units. |
| [GDAL](https://github.com/OSGeo/gdal) · [Read](https://github.com/OSGeo/gdal/blob/master/README.md) | Reproject, crop and resample geospatial source data before generating terrain. Pay attention to missing elevation values. |
| [Potree](https://github.com/potree/potree) · [Read](https://github.com/potree/potree/blob/develop/README.md) | Inspect large point clouds in WebGL. Set a point budget and examine how the image changes along a track. |
| [PotreeConverter](https://github.com/potree/PotreeConverter) · [Read](https://github.com/potree/PotreeConverter/blob/develop/README.md) | Build an octree for point-cloud streaming. Check the coarsest nodes and their first-visible detail. |
| [BlenderGIS](https://github.com/domlysz/BlenderGIS) · [Read](https://github.com/domlysz/BlenderGIS/blob/master/README.md) | Bring spatially referenced terrain and features into Blender. Keep a local origin for reliable editing. |
| [Terrain3D](https://github.com/TokisanGames/Terrain3D) · [Read](https://github.com/TokisanGames/Terrain3D/blob/main/README.md) | An editable terrain system for Godot. Compare high-frequency ground detail near the player with distant mesh density. |
| [Godot Voxel](https://github.com/Zylann/godot_voxel) · [Read](https://github.com/Zylann/godot_voxel/blob/master/README.md) | Explore editable volume terrain. Test caves, overhangs and the latency between a dig and its new collider. |
| [Godot Heightmap](https://github.com/Zylann/godot_heightmap_plugin) · [Read](https://github.com/Zylann/godot_heightmap_plugin/blob/master/README.md) | Study heightmap editing and texture painting. Check steep walls for stretched texels. |
| [DEM.Net](https://github.com/dem-net/DEM.Net) · [Read](https://github.com/dem-net/DEM.Net/blob/master/README.md) | Sample elevation along a route. Use the samples to form a road profile and smooth abrupt changes in camera pitch. |
| [Martini](https://github.com/mapbox/martini) · [Read](https://github.com/mapbox/martini/blob/main/README.md) | Generate a terrain mesh from a tile and an error tolerance. Compare triangle count at equal silhouette error. |
| [EZ-Tree](https://github.com/dgreenheck/ez-tree) · [Read](https://github.com/dgreenheck/ez-tree/blob/main/README.md) | Generate procedural tree variations. Keep trunk proportions consistent while tuning crown shape and branch density. |
| [Infinite World](https://github.com/brunosimon/infinite-world) · [Read](https://github.com/brunosimon/infinite-world/blob/master/readme.md) | Study procedural Three.js scenery. Move past a chunk boundary and watch for discontinuities or retained geometry. |
