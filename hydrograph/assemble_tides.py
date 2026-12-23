"""Put the fonts and background into tides.html. They come from the decrypted river page, or from a folder of files.
Usage: assemble_tides.py tides.html river_page.html|assets_folder output.html [saved_picture.jpg]
The output holds licensed fonts, so never commit it."""
import base64, io, pathlib, re, sys
from fontTools.ttLib import TTFont

def kind(b):
    if b[:4] in (b"wOF2", b"wOFF", b"OTTO", b"\0\1\0\0", b"true"): return "font"
    if b[:8] == b"\x89PNG\r\n\x1a\n": return "image/png"
    if b[:3] == b"\xff\xd8\xff": return "image/jpeg"
    if b[:4] == b"RIFF" and b[8:12] == b"WEBP": return "image/webp"

def main(template, source, output, saved=None):
    source = pathlib.Path(source)
    if source.is_dir():
        blobs = [p.read_bytes() for p in sorted(source.iterdir())]
    else:
        blobs = []
        for m in re.finditer(r"[A-Za-z0-9+/]{8000,}={0,2}", source.read_text("utf-8")):
            try: blobs.append(base64.b64decode(m[0]))
            except ValueError: pass
    page = pathlib.Path(template).read_text("utf-8")
    need = set("ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789 .,:'&()·–")
    fonts, plates = {}, []
    for b in blobs:
        k = kind(b)
        if k == "font":
            f = TTFont(io.BytesIO(b))
            name = (f["name"].getDebugName(4) or "").lower().replace(" ", "").replace("-", "")
            w = 600 if "semi" in name else 800 if "extra" in name else 700 if "bold" in name else f["OS/2"].usWeightClass
            missing = need - {chr(c) for c in f.getBestCmap()}
            print("font", w, len(b), "missing:", "".join(sorted(missing)) or "none")
            if missing: sys.exit("The font lacks characters the graphic needs")
            fonts[w] = b
        elif k:
            print(k, len(b)); plates.append((k, b))
    if not {600, 700, 800} <= set(fonts): sys.exit(f"Fonts missing, found {sorted(fonts)}")
    if len(plates) != 1: sys.exit(f"Expected one background picture, found {len(plates)}")
    uri = lambda k, b: f"data:{k};base64,{base64.b64encode(b).decode()}"
    css = "".join(f"@font-face{{font-family:PN;font-weight:{w};src:url({uri('font/ttf', b)})}}\n" for w, b in fonts.items())
    page = page.replace("/*FONTS*/", css).replace("__PLATE__", uri(*plates[0]))
    if saved: page = page.replace("__SAVED__", uri("image/jpeg", pathlib.Path(saved).read_bytes()))
    pathlib.Path(output).write_text(page, "utf-8")

main(*sys.argv[1:])
