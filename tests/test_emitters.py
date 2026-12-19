import unittest
from fencec.emitters import emit_ardupilot_lua, emit_qgc_fence
from fencec.geojson import Zone


class TestEmitters(unittest.TestCase):
    def setUp(self):
        self.zones = [
            Zone(
                name="Test Zone",
                ring=[(-79.40, 43.63), (-79.39, 43.63), (-79.39, 43.64)],
                floor_m=0.0,
                ceiling_m=150.0,
            )
        ]

    def test_qgc_fence_header_and_command(self):
        out = emit_qgc_fence(self.zones)
        lines = out.strip().splitlines()
        self.assertEqual(lines[0], "QGC WPL 110")
        self.assertEqual(len(lines), 4)
        self.assertIn("\t5002\t3\t", lines[1])

    def test_ardupilot_lua_contains_zone_and_rtl(self):
        out = emit_ardupilot_lua(self.zones)
        self.assertIn('name = "Test Zone"', out)
        self.assertIn("vehicle:set_mode(RTL_MODE)", out)
        self.assertIn("point_in_poly", out)


if __name__ == "__main__":
    unittest.main()
