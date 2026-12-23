# gfx

River and tide level graphics, redrawn about every 20 minutes from NOAA and USGS data and overwritten in place.

| River | Image |
|---|---|
| Saco River at Conway | [saco_conway_hydrograph.jpg](https://raw.githubusercontent.com/ryanbretonwx/gfx/main/saco_conway_hydrograph.jpg) |
| Carrabassett River at North Anson | [carrabassett_north_anson_hydrograph.jpg](https://raw.githubusercontent.com/ryanbretonwx/gfx/main/carrabassett_north_anson_hydrograph.jpg) |
| Sandy River at Mercer | [sandy_mercer_hydrograph.jpg](https://raw.githubusercontent.com/ryanbretonwx/gfx/main/sandy_mercer_hydrograph.jpg) |
| Kennebec River at North Sidney | [kennebec_north_sidney_hydrograph.jpg](https://raw.githubusercontent.com/ryanbretonwx/gfx/main/kennebec_north_sidney_hydrograph.jpg) |
| Kennebec River at Augusta | [kennebec_augusta_hydrograph.jpg](https://raw.githubusercontent.com/ryanbretonwx/gfx/main/kennebec_augusta_hydrograph.jpg) |
| Kennebec River at Hallowell | [kennebec_hallowell_hydrograph.jpg](https://raw.githubusercontent.com/ryanbretonwx/gfx/main/kennebec_hallowell_hydrograph.jpg) |
| Androscoggin River at Rumford | [androscoggin_rumford_hydrograph.jpg](https://raw.githubusercontent.com/ryanbretonwx/gfx/main/androscoggin_rumford_hydrograph.jpg) |

| Tide gauge | Image |
|---|---|
| Portland Harbor | [portland_tide_level.jpg](https://raw.githubusercontent.com/ryanbretonwx/gfx/main/portland_tide_level.jpg) |

- To run it now: **Actions > Hourly hydrograph > Run workflow**.
- If a gauge's data isn't available, its last good image stays.
- `hydrograph/rivers.enc` is the encrypted design. It needs the `GFX_KEY` repository secret.
- `hydrograph/tides.html` is the tide design. It borrows the fonts and background from `rivers.enc` when it runs. To add a coastal gauge, add a line to `GAUGES`.
