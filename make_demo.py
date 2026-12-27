from PIL import Image, ImageDraw

image = Image.new("RGB", (960, 240))
draw = ImageDraw.Draw(image)
for i, color in enumerate(("#183153", "#F6BC57", "#4DB6AC", "#F4F1EA")):
    draw.rectangle((i * 240, 0, (i + 1) * 240 - 1, 239), fill=color)
image.save("static/demo.png")
