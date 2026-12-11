"""Procedural smooth petal and leaf meshes."""

import math
import numpy as np


def _normal(a, b, c):
    n = np.cross(b - a, c - a)
    length = np.linalg.norm(n)
    if length < 1e-8:
        return np.array([0.0, 1.0, 0.0], dtype=float)
    return n / length


def make_petal(center, direction, length, width, color_a, color_b,
               rows=22, columns=14, lift=0.42, curl=0.10):
    """
    Build a gently cupped, tapered petal surface.
    direction points outward in the horizontal plane.
    Returns triangles as (vertices, normals, colors).
    """
    center = np.asarray(center, dtype=float)
    direction = np.asarray(direction, dtype=float)
    direction = direction / max(np.linalg.norm(direction), 1e-8)
    side = np.array([-direction[2], 0.0, direction[0]])
    side /= max(np.linalg.norm(side), 1e-8)

    grid = []
    for i in range(rows + 1):
        t = i / rows
        # Broad near the middle, rounded at the tip, narrow at the base.
        half_w = width * (math.sin(math.pi * (t ** 0.88)) ** 0.72)
        row = []
        for j in range(columns + 1):
            u = (j / columns) * 2.0 - 1.0
            p = center + direction * (length * t)
            p += side * (half_w * u)
            # A shallow bowl with a lifted tip and softly curled edges.
            p[1] += lift * math.sin(math.pi * t) + 0.16 * t * t
            p[1] += 0.18 * (u * u) * math.sin(math.pi * t)
            p[1] += curl * (abs(u) ** 2.0) * t
            row.append(p)
        grid.append(row)

    verts, norms, cols = [], [], []
    ca, cb = np.asarray(color_a), np.asarray(color_b)
    for i in range(rows):
        for j in range(columns):
            p00, p01 = grid[i][j], grid[i][j + 1]
            p10, p11 = grid[i + 1][j], grid[i + 1][j + 1]
            for tri in ((p00, p10, p11), (p00, p11, p01)):
                n = _normal(*tri)
                for p in tri:
                    t = min(1.0, max(0.0, i / rows))
                    u = abs((j / columns) * 2.0 - 1.0)
                    blend = min(1.0, 0.20 + 0.55 * t + 0.25 * u)
                    color = ca * (1.0 - blend) + cb * blend
                    verts.append(p)
                    norms.append(n)
                    cols.append(color)
    return (np.asarray(verts, dtype=np.float32),
            np.asarray(norms, dtype=np.float32),
            np.asarray(cols, dtype=np.float32))


def make_stem(start, end, radius=0.075, sides=10, color=(0.25, 0.43, 0.27)):
    """Create a tapered-looking cylinder between two points."""
    start, end = np.asarray(start, float), np.asarray(end, float)
    axis = end - start
    axis /= max(np.linalg.norm(axis), 1e-8)
    helper = np.array([0.0, 0.0, 1.0])
    if abs(np.dot(axis, helper)) > 0.92:
        helper = np.array([1.0, 0.0, 0.0])
    u = np.cross(axis, helper)
    u /= np.linalg.norm(u)
    v = np.cross(axis, u)

    verts, norms, cols = [], [], []
    for k in range(sides):
        a0 = 2 * math.pi * k / sides
        a1 = 2 * math.pi * (k + 1) / sides
        n0 = math.cos(a0) * u + math.sin(a0) * v
        n1 = math.cos(a1) * u + math.sin(a1) * v
        p0, p1 = start + radius * n0, start + radius * n1
        q0, q1 = end + radius * 0.72 * n0, end + radius * 0.72 * n1
        for p, n in ((p0, n0), (q0, n0), (q1, n1),
                     (p0, n0), (q1, n1), (p1, n1)):
            verts.append(p)
            norms.append(n)
            cols.append(color)
    return (np.asarray(verts, np.float32),
            np.asarray(norms, np.float32),
            np.asarray(cols, np.float32))
