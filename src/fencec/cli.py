"""Command-line interface for fencec."""

import argparse
import json
import sys
from pathlib import Path
from typing import List, Optional

from .clip import clip_polygon_to_bbox
from .emitters import emit_ardupilot_lua, emit_qgc_fence
from .geojson import Zone, extract_zones


def parse_bbox(raw: str):
    parts = [float(x.strip()) for x in raw.split(",")]
    if len(parts) != 4:
        raise ValueError("Expected 4 comma-separated floats")
    min_lon, min_lat, max_lon, max_lat = parts
    if min_lon >= max_lon or min_lat >= max_lat:
        raise ValueError("min values must be less than max values")
    return min_lon, min_lat, max_lon, max_lat


def main(argv: Optional[List[str]] = None) -> int:
    ap = argparse.ArgumentParser(
        prog="fencec",
        description="Compile GeoJSON NFZs to MAVLink (.fence) or ArduPilot Lua.",
    )
    ap.add_argument("input", type=Path, help="Input GeoJSON FeatureCollection")
    ap.add_argument(
        "--bbox",
        required=True,
        help="Mission bounding box: min_lon,min_lat,max_lon,max_lat",
    )
    ap.add_argument(
        "--format",
        choices=["fence", "lua"],
        default="fence",
        help="Output format (default: fence)",
    )
    ap.add_argument("-o", "--output", type=Path, help="Output file path (default: stdout)")
    args = ap.parse_args(argv)

    try:
        min_lon, min_lat, max_lon, max_lat = parse_bbox(args.bbox)
    except ValueError as exc:
        print(f"Error: invalid --bbox ({exc})", file=sys.stderr)
        return 2

    data = json.loads(args.input.read_text(encoding="utf-8"))
    clipped: List[Zone] = []
    for zone in extract_zones(data):
        out_ring = clip_polygon_to_bbox(zone.ring, min_lon, min_lat, max_lon, max_lat)
        if len(out_ring) >= 3:
            clipped.append(
                Zone(
                    name=zone.name,
                    ring=out_ring,
                    floor_m=zone.floor_m,
                    ceiling_m=zone.ceiling_m,
                )
            )

    output_text = (
        emit_qgc_fence(clipped) if args.format == "fence" else emit_ardupilot_lua(clipped)
    )

    if args.output:
        args.output.write_text(output_text, encoding="utf-8")
    else:
        sys.stdout.write(output_text)
    return 0
