"""Scene-space sampling for the EIDOS desktop display simulator."""

from functools import lru_cache
from pathlib import Path

import numpy as np
from PIL import Image, ImageEnhance, ImageFilter


def crop_box(width, height, aspect):
    a, b = map(int, aspect.split(":"))
    w = min(width, round(height * a / b))
    h = min(height, round(width * b / a))
    left, top = (width - w) // 2, (height - h) // 2
    return left, top, left + w, top + h


class StreetScene:
    def __init__(self):
        self.original = Image.open(Path(__file__).with_name("stevenson-square.webp")).convert("RGB")

    @lru_cache(maxsize=3)
    def exposed(self, iso, shutter):
        # An illustrative exposure change on a finished still, not sensor response.
        return ImageEnhance.Brightness(self.original).enhance((iso / 400) * (250 / shutter))

    @lru_cache(maxsize=3)
    def frame(self, iso, shutter, aspect, peaking):
        photo = self.exposed(iso, shutter)
        if peaking:
            edge = np.asarray(photo.convert("L").filter(ImageFilter.FIND_EDGES))
            pixels = np.array(photo)
            pixels[edge > 180] = [18, 244, 235]
            photo = Image.fromarray(pixels)
        box = crop_box(*photo.size, aspect)
        dim = ImageEnhance.Brightness(photo).enhance(0.42)
        dim.paste(photo.crop(box), box[:2])
        return dim

    @lru_cache(maxsize=4)
    def scope(self, iso, shutter, aspect, kind):
        # Horizontal position is preserved. Density at each level sets intensity.
        frame = self.exposed(iso, shutter)
        samples = np.asarray(frame.crop(crop_box(*frame.size, aspect)).resize((240, 200)))
        if kind == "Luma":
            samples = np.rint(samples @ [0.2126, 0.7152, 0.0722]).astype("uint8")[:, :, None]
        x = np.broadcast_to(np.arange(240), samples.shape[:2])
        output = np.zeros((108, 240, 3), dtype=np.uint8)
        for channel in range(samples.shape[2]):
            level = 107 - samples[:, :, channel].astype(int) * 107 // 255
            density = np.bincount((level * 240 + x).ravel(), minlength=108 * 240).reshape(108, 240)
            light = np.clip(np.log1p(density) * 85, 0, 255).astype("uint8")
            if kind == "Luma":
                output[:] = light[:, :, None]
            else:
                output[:, :, channel] = light
        return Image.fromarray(output)
