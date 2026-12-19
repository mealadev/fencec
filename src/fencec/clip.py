"""Pure-Python polygon clipping (Sutherland–Hodgman) against an axis-aligned bbox."""

from typing import Callable, List
from .geojson import Point


def clip_polygon_to_bbox(
    poly: List[Point],
    min_lon: float,
    min_lat: float,
    max_lon: float,
    max_lat: float,
) -> List[Point]:
    """Clip a polygon outer ring to [min_lon, max_lon] x [min_lat, max_lat]."""

    def clip_edge(
        pts: List[Point],
        inside_fn: Callable[[Point], bool],
        intersect_fn: Callable[[Point, Point], Point],
    ) -> List[Point]:
        if not pts:
            return []
        out: List[Point] = []
        prev = pts[-1]
        prev_in = inside_fn(prev)
        for curr in pts:
            curr_in = inside_fn(curr)
            if curr_in:
                if not prev_in:
                    out.append(intersect_fn(prev, curr))
                out.append(curr)
            elif prev_in:
                out.append(intersect_fn(prev, curr))
            prev, prev_in = curr, curr_in
        return out

    def ix_x(p1: Point, p2: Point, x: float) -> Point:
        t = (x - p1[0]) / (p2[0] - p1[0]) if p2[0] != p1[0] else 0.0
        return (x, p1[1] + t * (p2[1] - p1[1]))

    def ix_y(p1: Point, p2: Point, y: float) -> Point:
        t = (y - p1[1]) / (p2[1] - p1[1]) if p2[1] != p1[1] else 0.0
        return (p1[0] + t * (p2[0] - p1[0]), y)

    pts = poly[:-1] if len(poly) > 1 and poly[0] == poly[-1] else list(poly)
    pts = clip_edge(pts, lambda p: p[0] >= min_lon, lambda a, b: ix_x(a, b, min_lon))
    pts = clip_edge(pts, lambda p: p[0] <= max_lon, lambda a, b: ix_x(a, b, max_lon))
    pts = clip_edge(pts, lambda p: p[1] >= min_lat, lambda a, b: ix_y(a, b, min_lat))
    pts = clip_edge(pts, lambda p: p[1] <= max_lat, lambda a, b: ix_y(a, b, max_lat))
    return pts
