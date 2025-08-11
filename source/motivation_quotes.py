from random import choice

from art import text2art
from termcolor import colored

from source.colors import colors


class MotivationQuote:
    def __init__(self, quotes: list[str], colors: list[str] = colors) -> None:
        self.quotes: list[str] = quotes
        self.colors: list[str] = colors

    def return_random_quote(self, font: str = "random", color: str = "random", space: int = 1) -> str:
        chosen_quote: str = choice(self.quotes)
        art_quote: str = text2art(chosen_quote, font, space=space)
        if color == "random":
            color = choice(colors)
        return colored(art_quote, color, force_color=True)
