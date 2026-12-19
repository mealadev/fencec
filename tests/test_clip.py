import unittest
from fencec.clip import clip_polygon_to_bbox


class TestClipPolygonToBbox(unittest.TestCase):
    def test_inside_polygon_unchanged(self):
        poly = [(-1.0, -1.0), (1.0, -1.0), (1.0, 1.0), (-1.0, 1.0), (-1.0, -1.0)]
        clipped = clip_polygon_to_bbox(poly, -2.0, -2.0, 2.0, 2.0)
        self.assertEqual(len(clipped), 4)

    def test_outside_polygon_empty(self):
        poly = [(10.0, 10.0), (12.0, 10.0), (12.0, 12.0), (10.0, 12.0), (10.0, 10.0)]
        clipped = clip_polygon_to_bbox(poly, -2.0, -2.0, 2.0, 2.0)
        self.assertEqual(clipped, [])

    def test_partial_overlap_clamped(self):
        poly = [(0.0, 0.0), (4.0, 0.0), (4.0, 4.0), (0.0, 4.0), (0.0, 0.0)]
        clipped = clip_polygon_to_bbox(poly, -1.0, -1.0, 2.0, 2.0)
        self.assertGreaterEqual(len(clipped), 3)
        for lon, lat in clipped:
            self.assertLessEqual(lon, 2.0)
            self.assertLessEqual(lat, 2.0)
            self.assertGreaterEqual(lon, -1.0)
            self.assertGreaterEqual(lat, -1.0)


if __name__ == "__main__":
    unittest.main()
