
"""A romantic seven-flower peony bouquet for Bloom Atelier."""

import math
import random
import numpy as np

from petals import make_petal, make_stem
from settings import (
    IVORY, BLUSH, DUSTY_PINK, DEEP_ROSE, PETAL_LIGHT,
    STEM, SAGE, LEAF_LIGHT, LEAF_DARK, CENTER
)


def make_bloom(center, seed, colors, scale=1.0):
    """Create one layered peony flower."""

    random.seed(seed)

    meshes = []
    beads = []

    flower_center = np.array(center, dtype=float)

    layers = [
        (13, 0.96, 0.48, -0.08, 0.17),
        (11, 0.78, 0.43,  0.08, 0.30),
        (9,  0.60, 0.35,  0.20, 0.40),
    ]

    for layer_index, (count, length, width, y_offset, lift) in enumerate(layers):

        offset = (layer_index % 2) * math.pi / count

        for k in range(count):

            angle = (
                2 * math.pi * k / count
                + offset
                + random.uniform(-0.06, 0.06)
            )

            direction = np.array([
                math.cos(angle),
                0.0,
                math.sin(angle)
            ])

            base = flower_center + np.array([0, y_offset * scale, 0])
            base += direction * (0.04 + layer_index * 0.055) * scale

            meshes.append(make_petal(
                base,
                direction,
                length * scale * random.uniform(0.93, 1.07),
                width * scale * random.uniform(0.92, 1.08),
                colors[0] if layer_index == 0 else colors[1],
                colors[2],
                rows=16,
                columns=10,
                lift=lift * scale,
                curl=0.13
            ))

    # Golden flower centre.
    for _ in range(38):

        theta = random.uniform(0, 2 * math.pi)
        radius = 0.07 + 0.19 * scale * math.sqrt(random.random())

        beads.append((
            flower_center[0] + math.cos(theta) * radius,
            flower_center[1] + random.uniform(-0.035, 0.08),
            flower_center[2] + math.sin(theta) * radius,
            random.uniform(0.018, 0.035) * scale
        ))

    return meshes, beads


def make_ribbon():
    """Create a decorative satin ribbon around the bouquet stems."""

    meshes = []

    pink = (0.53, 0.20, 0.27)
    light = (0.82, 0.49, 0.48)

    # Ribbon band around the gathered stems.
    verts, norms, cols = [], [], []

    segments = 48
    bottom = -2.45
    top = -2.18
    radius = 0.43

    for i in range(segments):

        a0 = 2 * math.pi * i / segments
        a1 = 2 * math.pi * (i + 1) / segments

        p0 = np.array([radius * math.cos(a0), bottom, radius * math.sin(a0)])
        p1 = np.array([radius * math.cos(a1), bottom, radius * math.sin(a1)])
        p2 = np.array([radius * math.cos(a1), top, radius * math.sin(a1)])
        p3 = np.array([radius * math.cos(a0), top, radius * math.sin(a0)])

        normal = np.array([
            math.cos((a0 + a1) / 2),
            0,
            math.sin((a0 + a1) / 2)
        ])

        for point in (p0, p1, p2, p0, p2, p3):
            verts.append(point)
            norms.append(normal)
            cols.append(pink)

    meshes.append((
        np.asarray(verts, dtype=np.float32),
        np.asarray(norms, dtype=np.float32),
        np.asarray(cols, dtype=np.float32)
    ))

    # Two soft ribbon loops.
    meshes.append(make_petal(
        (-0.12, -2.16, 0.38),
        (-1, 0, 0),
        0.76, 0.24,
        light, pink,
        rows=14, columns=9,
        lift=0.12, curl=0.12
    ))

    meshes.append(make_petal(
        (0.12, -2.16, 0.38),
        (1, 0, 0),
        0.76, 0.24,
        light, pink,
        rows=14, columns=9,
        lift=0.12, curl=0.12
    ))

    # Ribbon tails.
    meshes.append(make_petal(
        (-0.12, -2.22, 0.39),
        (-1, 0, 0),
        0.48, 0.13,
        pink, light,
        rows=12, columns=8,
        lift=0.08, curl=0.08
    ))

    meshes.append(make_petal(
        (0.12, -2.22, 0.39),
        (1, 0, 0),
        0.48, 0.13,
        pink, light,
        rows=12, columns=8,
        lift=0.08, curl=0.08
    ))

    return meshes


def bouquet(seed=12, palette="blush"):

    random.seed(seed)

    if palette == "ivory":
        colors = (
            IVORY,
            (1.0, 0.97, 0.89),
            (0.91, 0.82, 0.69)
        )

    elif palette == "berry":
        colors = (
            DEEP_ROSE,
            DUSTY_PINK,
            (0.94, 0.56, 0.62)
        )

    else:
        colors = (
            DUSTY_PINK,
            BLUSH,
            PETAL_LIGHT
        )

    meshes = []
    beads = []

    # Seven peonies arranged in a natural bouquet shape.
    flowers = [
        # Main center
        ((0.00, 2.65, 0.00), 1.00),

        # Upper and middle flowers
        ((-1.05, 2.30, 0.15), 0.92),
        ((1.05, 2.30, 0.15), 0.92),
        ((-0.55, 2.85, -0.85), 0.90),
        ((0.55, 2.85, -0.85), 0.90),
        ((0.00, 3.15, -0.75), 0.85),

        # Lower flowers
        ((-0.80, 1.95, 0.85), 0.88),
        ((0.80, 1.95, 0.85), 0.88),
        ((-1.45, 2.00, 0.65), 0.82),
        ((1.45, 2.00, 0.65), 0.82),
        ((0.00, 1.90, 1.15), 0.80),

        # Outer flowers
        ((-1.55, 2.65, -0.45), 0.82),
        ((1.55, 2.65, -0.45), 0.82),

        # New flowers
        ((-1.90, 2.45, -0.90), 0.76),
        ((1.90, 2.45, -0.90), 0.76),
        ((-1.90, 1.95, 0.15), 0.74),
        ((1.90, 1.95, 0.15), 0.74),
        ((-0.85, 3.35, -0.35), 0.75),
        ((0.85, 3.35, -0.35), 0.75),
        ((-0.45, 2.15, 1.45), 0.72),
        ((0.45, 2.15, 1.45), 0.72),
    ]

    # Individual stems gathered toward the bottom.
    for index, (position, scale) in enumerate(flowers):

        x, y, z = position

        start = (
            x * 0.18,
            -3.65,
            z * 0.18
        )

        end = (
            x * 0.76,
            y - 0.25,
            z * 0.76
        )

        meshes.append(make_stem(
            start,
            end,
            radius=0.055,
            color=STEM
        ))

        # Add the flower head.
        flower_meshes, flower_beads = make_bloom(
            position,
            seed + index * 37,
            colors,
            scale
        )

        meshes.extend(flower_meshes)
        beads.extend(flower_beads)

    # Decorative leaves between the flowers.
    leaf_positions = [
        (-0.65, -0.65, 0.15, 1),
        (0.65, -0.35, 0.30, -1),
        (-0.85, 0.15, -0.15, 1),
        (0.85, 0.30, -0.15, -1),
        (0.0, 0.10, 0.85, 1),
    ]

    for x, y, z, direction in leaf_positions:

        meshes.append(make_petal(
            (x * 0.5, y, z * 0.5),
            (direction, 0, 0.35),
            1.05,
            0.32,
            SAGE,
            LEAF_LIGHT,
            rows=16,
            columns=9,
            lift=0.18,
            curl=0.06
        ))

    # Gathered bouquet ribbon.
    meshes.extend(make_ribbon())

    return meshes, beads


def build_flower(seed=12, palette="blush"):
    return bouquet(seed, palette)
