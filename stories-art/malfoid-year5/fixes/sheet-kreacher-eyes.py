"""Turn Kreacher's irises grey (they came out green, taken from the reference sheet). No model: only green pixels inside the two
irises change. python3 sheet-kreacher-eyes.py, with numpy and Pillow."""
import os
import numpy as np
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
IRISES = [(532, 619, 46), (792, 598, 49)]   # centre x, y and radius in the 1530 x 2720 sheet

image = Image.open(os.path.join(HERE, '../originals/sheet-kreacher-green.jpg')).convert('RGB')
rgb = np.asarray(image).astype(float)
hue, sat, _ = (np.asarray(image.convert('HSV')).astype(float)[..., i] for i in range(3))
y, x = np.mgrid[0:rgb.shape[0], 0:rgb.shape[1]]
inside = np.zeros(hue.shape, bool)
for cx, cy, radius in IRISES:
    inside |= (x - cx) ** 2 + (y - cy) ** 2 <= radius ** 2
# how green a pixel is, 0 to 1, with soft edges so no ring of colour is left behind
weight = np.clip((hue - 30) / 12, 0, 1) * np.clip((150 - hue) / 20, 0, 1) * np.clip((sat - 15) / 25, 0, 1) * inside
light = rgb @ [0.299, 0.587, 0.114]
grey = np.clip(np.stack([light * 0.99, light * 1.0, light * 1.02], -1), 0, 255)
out = rgb + (grey - rgb) * weight[..., None]
Image.fromarray(out.round().astype(np.uint8)).save(os.path.join(HERE, '../originals/sheet-kreacher.jpg'), quality=95)
print('changed pixels:', int((weight > 0.05).sum()))
