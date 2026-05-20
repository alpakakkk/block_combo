# figures.py

import random
from dataclasses import dataclass


COLORS = [
    (56, 189, 248),   # blue
    (251, 113, 133),  # pink
    (74, 222, 128),   # green
    (250, 204, 21),   # yellow
    (192, 132, 252),  # purple
    (45, 212, 191),   # cyan
]


@dataclass
class Piece:
    name: str
    shape: list
    color: tuple


FIGURES = [
    {"name": "1 block", "shape": [[1]]},

    {"name": "horizontal 2", "shape": [[1, 1]]},
    {"name": "horizontal 3", "shape": [[1, 1, 1]]},
    {"name": "horizontal 4", "shape": [[1, 1, 1, 1]]},
    {"name": "horizontal 5", "shape": [[1, 1, 1, 1, 1]]},

    {"name": "vertical 4", "shape": [[1], [1], [1], [1]]},
    {"name": "vertical 5", "shape": [[1], [1], [1], [1], [1]]},

    {"name": "square 2x2", "shape": [[1, 1], [1, 1]]},
    {"name": "square 3x3", "shape": [[1, 1, 1], [1, 1, 1], [1, 1, 1]]},

    {"name": "corner 1", "shape": [[1, 1], [1, 0]]},
    {"name": "corner 2", "shape": [[1, 1], [0, 1]]},
    {"name": "corner 3", "shape": [[1, 0], [1, 1]]},
    {"name": "corner 4", "shape": [[0, 1], [1, 1]]},

    {"name": "L 1", "shape": [[1, 0], [1, 0], [1, 1]]},
    {"name": "L 2", "shape": [[0, 1], [0, 1], [1, 1]]},

    {"name": "Г 1", "shape": [[1, 1], [1, 0], [1, 0]]},
    {"name": "Г 2", "shape": [[1, 1], [0, 1], [0, 1]]},

    {"name": "long L 1", "shape": [[1, 0, 0], [1, 1, 1]]},
    {"name": "long L 2", "shape": [[0, 0, 1], [1, 1, 1]]},

    {"name": "long Г 1", "shape": [[1, 1, 1], [1, 0, 0]]},
    {"name": "long Г 2", "shape": [[1, 1, 1], [0, 0, 1]]},

    {"name": "T down", "shape": [[1, 1, 1], [0, 1, 0]]},
    {"name": "T up", "shape": [[0, 1, 0], [1, 1, 1]]},
    {"name": "T right", "shape": [[1, 0], [1, 1], [1, 0]]},
    {"name": "T left", "shape": [[0, 1], [1, 1], [0, 1]]},

    {"name": "Z horizontal", "shape": [[1, 1, 0], [0, 1, 1]]},
    {"name": "S horizontal", "shape": [[0, 1, 1], [1, 1, 0]]},
    {"name": "Z vertical", "shape": [[1, 0], [1, 1], [0, 1]]},
    {"name": "S vertical", "shape": [[0, 1], [1, 1], [1, 0]]},

    {"name": "rectangle 3x2", "shape": [[1, 1, 1], [1, 1, 1]]},
    {"name": "rectangle 2x3", "shape": [[1, 1], [1, 1], [1, 1]]},
]


def copy_shape(shape):
    return [row[:] for row in shape]


def get_figure_by_name(name):
    for figure in FIGURES:
        if figure["name"] == name:
            return figure

    raise ValueError(f"Figure with name {name} not found")


def create_piece_by_name(name):
    figure = get_figure_by_name(name)

    return Piece(
        name=figure["name"],
        shape=copy_shape(figure["shape"]),
        color=random.choice(COLORS),
    )


def create_random_piece():
    figure = random.choice(FIGURES)

    return Piece(
        name=figure["name"],
        shape=copy_shape(figure["shape"]),
        color=random.choice(COLORS),
    )