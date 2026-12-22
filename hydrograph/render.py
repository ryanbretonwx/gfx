"""Open the live hydrograph page, wait for NOAA data, and save the graphic as a JPG.
Usage: render.py page.html out.jpg   (exits with an error, writing nothing, if data isn't live)"""
import base64, os, pathlib, sys
from playwright.sync_api import sync_playwright

def render(page_file, out, channel="chrome", setup=None):
    with sync_playwright() as p:
        browser = p.chromium.launch(channel=channel)
        page = browser.new_page(viewport={"width": 1920, "height": 1080})
        if setup:
            setup(page)
        page.goto(pathlib.Path(page_file).resolve().as_uri())
        page.wait_for_selector("body[data-ready]", timeout=30000)
        for attempt in range(4):
            page.wait_for_function("!busy", timeout=90000)
            if page.evaluate("live"):
                break
            print("Not live yet:", page.inner_text("#msg"))
            page.wait_for_timeout(20000 if not setup else 100)
            page.evaluate("load()")
        else:
            page.wait_for_function("!busy", timeout=90000)
        if not page.evaluate("live"):
            sys.exit("NOAA data unavailable; keeping the previous image. " + page.inner_text("#msg"))
        data = page.evaluate("document.getElementById('c').toDataURL('image/jpeg', 1)")
        print("River level:", page.evaluate("D.obs[D.obs.length-1][1] + ' ft at ' + new Date(D.obs[D.obs.length-1][0]).toISOString()"))
        browser.close()
    img = base64.b64decode(data.split(",")[1])
    tmp = str(out) + ".tmp"
    pathlib.Path(tmp).write_bytes(img)
    os.replace(tmp, out)

if __name__ == "__main__":
    render(sys.argv[1], sys.argv[2])
