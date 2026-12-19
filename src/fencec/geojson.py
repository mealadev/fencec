"""Extract normalized polygon features from GeoJSON FeatureCollections."""

from dataclasses import dataclass
from typing import List, Optional, Tuple

Point = Tuple[float, float]  # (lon, lat)


@dataclass(frozen=True)
class Zone:
    name: str
    ring: List[Point]
    floor_m: Optional[float] = None
    ceiling_m: Optional[float] = None


def _to_float_or_none(val) -> Optional[float]:
    if val is None:
        return None
    try:
        return float(val)
    except (TypeError, ValueError):
        return None


def extract_zones(geojson: dict) -> List[Zone]:
    """Extract (name, outer_ring, floor_m, ceiling_m) from Polygon/MultiPolygon features."""
    results: List[Zone] = []
    for i, feat in enumerate(geojson.get("features", [])):
        props = feat.get("properties") or {}
        name = str(props.get("name") or props.get("id") or f"nfz_{i}")
        floor_m = _to_float_or_none(props.get("floor_m"))
        ceiling_m = _to_float_or_none(props.get("ceiling_m"))

        geom = feat.get("geometry") or {}
        gtype = geom.get("type")
        coords = geom.get("coordinates") or []

        if gtype == "Polygon" and coords:
            ring = [(float(p[0]), float(p[1])) for p in coords[0]]
            results.append(Zone(name=name, ring=ring, floor_m=floor_m, ceiling_m=ceiling_m))
        elif gtype == "MultiPolygon":
            for j, poly in enumerate(coords):
                if poly:
                    ring = [(float(p[0]), float(p[1])) for p in poly[0]]
                    results.append(
                        Zone(
                            name=f"{name}_{j}",
                            ring=ring,
                            floor_m=floor_m,
                            ceiling_m=ceiling_m,
                        )
                    )
    return results
