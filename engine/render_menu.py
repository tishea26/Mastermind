from rich.text import Text
from rich.console import Group
from engine.enums import COLOR_TO_RICH, LETTER_TO_COLOR, Color
from engine.game import Game

def render_legend(colors):
    legend = Text()

    for letter, color in sorted(
        LETTER_TO_COLOR.items(),
        key=lambda item: item[0]
    ):
        if color in colors:
            legend.append(f"  {letter}  ", style="bold #4cb2ff")
            legend.append("● \n", style=COLOR_TO_RICH[color])

    return legend

def render_line(proposition, resultat):
    t = Text()
    t.append(" ")
    for c in proposition:
        t.append("● ", style=COLOR_TO_RICH[c])

    t.append("   ")

    for r in resultat:
        t.append("● ", style=COLOR_TO_RICH[r])

    return t

def render_game(game, helper):
    title = Text()
    title.append("\n\n===========", style="#4cb2ff")
    title.append(" Mastermind ", style="bold #e872ff")
    title.append("===========\n", style="#4cb2ff")

    if game.error_message is not None:
        title.append("\n ⚠ ", style="bold #f04343")
        title.append(game.error_message + "\n", style="#f04343")

    title.append("\n")
    if game.activated_help:
        title.append(" Aides activées\n", style="#47e83b")
    title.append(" Pour désactiver/activer les aides, \n ajoutez 'h' à la fin de votre proposition\n\n", style="#47e83b")
    if game.facile:
        title.append(" 4 pins, 6 couleurs\n", style="#fff372")
    else:
        title.append(" 6 pins, 10 couleurs\n", style="#fff372")

    title.append(f" Tour : {game.turn}\n", style="#fff372")

    lines = [render_line(p, r) for p, r in game.history]

    h = Text()
    if game.activated_help and helper is not None:
        h.append(" \n")
        h.append("⚠ ", style="bold #f04343")
        h.append("Incompatible avec la proposition : ", style="#f04343")
        for c in helper:
            h.append("● ", style=COLOR_TO_RICH[c])
        h.append("\n")

    footer = Text()
    footer.append("\n Entrez votre proposition", style="#4cb2ff")

    return Group(
        title,
        render_legend(game.colors),
        *lines,
        h,
        footer
    )

def render_winwin(game):
    title = Text()
    title.append("\n\n===========", style="#4cb2ff")
    title.append(" Mastermind ", style="bold #e872ff")
    title.append("===========\n\n", style="#4cb2ff")
    title.append(f" Bravo, tu as gagné en {game.turn} tours !", style="#fff372")

    lines = [render_line(p, r) for p, r in game.history]

    footer = Text()

    return Group(
        title,
        Text("\n"),
        *lines,
        footer
    )

def render_first_menu():
    t = Text()
    t.append("\n\n===========", style="#4cb2ff")
    t.append(" Mastermind ", style="bold #e872ff")
    t.append("===========\n\n", style="#4cb2ff")
    t.append(f" En quelle difficulté voulez-vous jouer ?\n\n", style="#fff372")
    t.append(" [1] ", style = "#30f1ce")
    t.append("facile\n", style = "#17957e")
    t.append(" [2] ", style = "#30f1ce")
    t.append("difficile\n\n", style = "#17957e")
    t.append(" Vous pouvez ajouter 'h' après le choix\n de la difficulté pour activer les aides.\n", style="#fff372")
    return t
