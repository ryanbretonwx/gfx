"""Draw every graphic on a page from live NOAA data and save each one as <file>_<ending>.jpg.
Usage: render.py page.html output_folder [ending]     (ending is "hydrograph" unless given)
A gauge whose data isn't available keeps its previous image, and the run ends with an error."""
import base64, os, pathlib, sys
from playwright.sync_api import sync_playwright

# Station banner sizes (Dec. 26, 2026): title 72 px Extrabold, subtitle 50 px Semibold, centered in the white bar.
# The encrypted river page still asks for the older 58/40 px sizes, so its two banner lines are resized as they are drawn.
# Pages that already use the new sizes come out the same. Drop this once rivers.enc itself has the new sizes.
BANNER = """(() => {
  const draw = CanvasRenderingContext2D.prototype.fillText;
  CanvasRenderingContext2D.prototype.fillText = function (s, x, y, ...rest) {
    const title = y > 80 && y < 92, sub = y > 124 && y < 138;
    if (Math.abs(x - 1070) > 2 || this.textAlign !== "center" || !(title || sub)) return draw.call(this, s, x, y, ...rest);
    this.save();
    const [weight, size, base] = title ? [800, 72, 89] : [600, 50, 136];
    const family = this.font.replace(/^.*?px\\s*/, "");
    this.font = `${weight} ${size}px ${family}`;
    const w = this.measureText(s).width;
    if (w > 1460) this.font = `${weight} ${size * 1460 / w}px ${family}`;
    draw.call(this, s, 1070, base);
    this.restore();
  };
})()"""

def render_all(page_file, folder, ending="hydrograph", channel="chrome", setup=None, wait=15000):
    uri, failed = pathlib.Path(page_file).resolve().as_uri(), []
    with sync_playwright() as p:
        browser = p.chromium.launch(channel=channel)
        page = browser.new_page()
        page.goto(uri)
        rivers = page.evaluate("typeof GAUGES === 'object' ? GAUGES : RIVERS")
        page.close()
        for gauge, info in rivers.items():
            page = browser.new_page(viewport={"width": 1920, "height": 1080})
            try:
                page.add_init_script(BANNER)
                if setup:
                    setup(page)
                page.goto(f"{uri}#{gauge}")
                page.wait_for_selector("body[data-ready]", timeout=30000)
                for attempt in range(3):
                    if attempt:
                        page.wait_for_timeout(wait)
                        page.evaluate("void load()")
                    page.wait_for_function("!busy", timeout=90000)
                    if page.evaluate("live && GAUGE") == gauge:
                        break
                    print(f"{gauge}: {page.inner_text('#msg')}")
                else:
                    raise RuntimeError("NOAA data unavailable")
                data = page.evaluate("document.getElementById('c').toDataURL('image/jpeg', 1)")
                print(gauge, page.evaluate("JSON.stringify({now:D.obs[D.obs.length-1][1],at:new Date(D.obs[D.obs.length-1][0]).toISOString(),forecastMax:Math.max(...D.fc.map(p=>p[1])),stages:D.cats,record:D.record})"))
                out = pathlib.Path(folder) / f"{info['file']}_{ending}.jpg"
                tmp = out.with_suffix(".tmp")
                tmp.write_bytes(base64.b64decode(data.split(",")[1]))
                os.replace(tmp, out)
            except Exception as e:
                print(f"::error::{info['title']} not updated, previous image kept: {e}")
                failed.append(gauge)
            page.close()
        browser.close()
    return failed

if __name__ == "__main__":
    sys.exit(1 if render_all(*sys.argv[1:4]) else 0)
