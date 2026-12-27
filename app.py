import os
import re

from flask import Flask, jsonify, render_template, request
from PIL import Image, ImageOps, UnidentifiedImageError

app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 8 * 1024 * 1024
HEX = re.compile(r"^#[0-9a-fA-F]{6}$")


def luminance(color):
    rgb = [int(color[i:i+2], 16) / 255 for i in (1, 3, 5)]
    linear = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
              for c in rgb]
    return sum(c * w for c, w in zip(linear, (0.2126, 0.7152, 0.0722)))


@app.get("/")
def index():
    return render_template("index.html", student=os.getenv("GITHUB_USER", "Boldevstudio"))


@app.get("/health")
def health():
    return jsonify(status="ok")


@app.errorhandler(413)
def too_large(_error):
    return jsonify(error="Plik przekracza limit 8 MB."), 413


@app.post("/api/palette")
def palette():
    file = request.files.get("image")
    if not file or not file.filename:
        return jsonify(error="Wybierz obraz."), 400
    try:
        with Image.open(file.stream) as source:
            if source.format not in {"JPEG", "PNG", "WEBP"}:
                return jsonify(error="Dozwolone formaty: JPG, PNG i WebP."), 400
            if source.width * source.height > 16_000_000:
                return jsonify(error="Obraz przekracza 16 megapikseli."), 400
            source = ImageOps.exif_transpose(source)
            source.thumbnail((256, 256), Image.Resampling.NEAREST)
            rgba = source.convert("RGBA")
            rgb = Image.new("RGB", rgba.size, "white")
            rgb.paste(rgba, mask=rgba.getchannel("A"))
            quantized = rgb.quantize(colors=4, method=Image.Quantize.MEDIANCUT)
            palette_data = quantized.getpalette()
            counts = sorted(quantized.getcolors(), reverse=True)
            colors = [
                "#" + "".join(f"{v:02X}" for v in palette_data[i*3:i*3+3])
                for _, i in counts
            ]
            return jsonify(colors=colors)
    except (UnidentifiedImageError, OSError, ValueError, Image.DecompressionBombError):
        return jsonify(error="Nie można odczytać obrazu."), 400


@app.post("/api/contrast")
def contrast():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify(error="Podaj dwa kolory HEX."), 400
    fg, bg = data.get("foreground"), data.get("background")
    if not all(isinstance(c, str) and HEX.fullmatch(c) for c in (fg, bg)):
        return jsonify(error="Użyj kolorów w formacie #RRGGBB."), 400
    a, b = sorted((luminance(fg), luminance(bg)))
    ratio = (b + 0.05) / (a + 0.05)
    return jsonify(ratio=round(ratio, 2), aa_normal=ratio >= 4.5,
                   aa_large=ratio >= 3, aaa_normal=ratio >= 7)


if __name__ == "__main__":
    app.run(host=os.getenv("APP_HOST", "127.0.0.1"), port=5000, debug=False)
