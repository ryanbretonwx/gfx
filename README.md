# gfx

Weather graphics. `saco_conway_hydrograph.png` is redrawn about once an hour from NOAA and USGS data and overwritten in place.

Image link: https://raw.githubusercontent.com/ryanbretonwx/gfx/main/saco_conway_hydrograph.png

- To run it now: **Actions > Hourly hydrograph > Run workflow**.
- If NOAA data isn't available, the last good image stays.
- `hydrograph/saco_conway.enc` is the encrypted design. It needs the `GFX_KEY` repository secret.
