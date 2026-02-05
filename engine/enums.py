from enum import Enum, auto

class Color(Enum):
    BLUE = auto()
    GREEN = auto()
    YELLOW = auto()
    ORANGE = auto()
    RED = auto()
    PURPLE = auto()
    WHITE = auto()
    BLACK = auto()
    BROWN = auto()
    PINK = auto()


LETTER_TO_COLOR = {
    "b": Color.BLUE,
    "g": Color.GREEN,
    "y": Color.YELLOW,
    "o": Color.ORANGE,
    "r": Color.RED,
    "v": Color.PURPLE,
    "w": Color.WHITE,
    "n": Color.BLACK,
    "m": Color.BROWN,
    "p": Color.PINK,
}

COLOR_TO_RICH = {
    Color.BLUE: "#4cb2ff",
    Color.GREEN: "#2be60f",
    Color.YELLOW: "#fffd00",
    Color.ORANGE: "#ff8e00",
    Color.RED: "#f04343",
    Color.PURPLE: "#8900ce",
    Color.WHITE: "#ffffff",
    Color.BLACK: "#686868",
    Color.BROWN: "#7b4310",
    Color.PINK: "#ff79e6",
}
