import json
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree

from simulations.camera_geometry import diagram, floor_limit, read_angles


class CameraGeometryTest(unittest.TestCase):
    def test_floor(self):
        self.assertAlmostEqual(floor_limit(290, 45), 290)
        self.assertLess(floor_limit(290, 45 + 7.5), 290)

    def test_enclosure_and_bumper(self):
        # The lid blocks sight of the first 300 mm even at steep pitch.
        self.assertAlmostEqual(floor_limit(300, 70, [(60, 240), (120, 100)]), 300)

    def test_invalid_geometry(self):
        for angle in (0, 90, -5):
            with self.assertRaises(ValueError):
                floor_limit(290, angle)
        with self.assertRaises(ValueError):
            floor_limit(290, 45, [(80, 290)])

    def test_m04(self):
        data = {
            "eeprom": {"cameraData": [[0, {
                "height": 2160, "intrinsicMatrix": [[], [0, 3096.57593, 1225.25366]]
            }]]},
            "queried": {"left_intrinsics_640x400": [[], [0, 400.20917, 195.83195]]},
        }
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "camera.json"
            path.write_text(json.dumps(data))
            rgb, left = read_angles(path)
            self.assertEqual(round(floor_limit(290, rgb)), 962)
            self.assertEqual(round(floor_limit(290, left)), 571)
            svg = path.with_suffix(".svg")
            diagram(svg, "A & B", [(0, 962, 571)], 290, 100, [])
            self.assertIn("RGB · 862 mm", "".join(ElementTree.parse(svg).getroot().itertext()))
