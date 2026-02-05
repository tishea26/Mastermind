from engine.verif import incompatible, verifie
from engine.enums import Color, LETTER_TO_COLOR
from engine.game import Game
from engine.render_menu import render_game, render_winwin, render_first_menu
import random
from rich.console import Console

console = Console()

def read_input():
    return input(" > ").strip().lower()

def genere_solution(longueur: int, couleurs: list[Color]) -> list[Color]:
    return [random.choice(couleurs) for _ in range(longueur)]

def parse_proposition(saisie: str, longueur: int):
    saisie = saisie.lower().strip()

    if len(saisie) < longueur:
        return False,None

    try:
        l = [LETTER_TO_COLOR[c] for c in saisie[:longueur]]
        if "h" in saisie[longueur:]:
            return True,l
        return False,l
    except KeyError:
        return False,None

def jeu(facile, activated_help):
    if facile :
        longueur = 4
        game = Game(colors=list(Color)[:6], facile=facile, activated_help=activated_help)
    else:
        longueur = 6
        game = Game(colors=list(Color), facile=facile, activated_help=activated_help)
    couleurs = list(Color)
    if facile:
        couleurs = couleurs[:6]
    solution = genere_solution(longueur, couleurs)
    helper = None
    while True:
        console.clear()
        console.print(render_game(game, helper))

        saisie = read_input()

        h, proposition = parse_proposition(saisie, longueur)
        if proposition is None or any(c not in couleurs for c in proposition):
            game.set_error(
                f"'{saisie}' n'est pas valide "
                f"({longueur} lettres parmi les couleurs autorisées)"
            )
            continue
        game.clear_error()

        game.set_helper((game.activated_help and not h) or (h and not game.activated_help))
        if not game.activated_help:
            helper = None
        resultat = verifie(proposition, solution)
        if game.activated_help:
            helper = incompatible(game.history, proposition)
        game.set_helper(helper)
        game.add_guess(proposition, resultat)

        if resultat.count(Color.BLACK) == longueur:
            console.clear()
            console.print(render_winwin(game))
            console.print("\n[bold green]  GG t'es trop fort bebou[/bold green]\n")
            break

if __name__ == "__main__":
    console.clear()
    console.print(render_first_menu())
    saisie = read_input()
    helpers = False
    easy = True
    while len(saisie) == 0 or saisie[0] not in "12":
        console.print("[bold red]Choix invalide, réessayez.[/bold red]")
        saisie = read_input()
    if saisie[0] == "2":
        easy = False
    if len(saisie) > 1 and "h" in saisie:
        helpers = True
    jeu(easy, helpers)
