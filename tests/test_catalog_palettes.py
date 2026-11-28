import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def luminance(value):
    channels = [int(value[i:i+2], 16) / 255 for i in (1, 3, 5)]
    linear = [v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4 for v in channels]
    return sum(v * w for v, w in zip(linear, (.2126, .7152, .0722)))

def contrast(a, b):
    x, y = sorted((luminance(a), luminance(b)))
    return (y + .05) / (x + .05)

class CatalogPaletteTests(unittest.TestCase):
    def test_accent_background_contrast(self):
        products = json.loads((ROOT / 'ops-catalog.json').read_text())['products']
        for product in products:
            p = product['brandPalette']
            with self.subTest(product=product['id']):
                self.assertGreaterEqual(contrast(p['lightAccent'], p['lightBackground']), 4.5)
                self.assertGreaterEqual(contrast(p['darkAccent'], p['darkBackground']), 4.5)
                self.assertGreaterEqual(contrast(p['lightAccent'], '#ffffff'), 4.5)
