from __future__ import annotations

import tkinter as tk
from tkinter import ttk

from .views.menu import MenuFrame
from .views.game import GameFrame


def main() -> None:
    root = tk.Tk()
    root.title("Blackjack")
    root.geometry("480x320")

    current: dict[str, ttk.Frame] = {"frame": None}

    def show_menu() -> None:
        if current["frame"] is not None:
            current["frame"].destroy()
        menu = MenuFrame(root, on_new_game=show_game)
        menu.pack(fill="both", expand=True)
        current["frame"] = menu

    def show_game() -> None:
        if current["frame"] is not None:
            current["frame"].destroy()
        game = GameFrame(root, on_back_to_menu=show_menu)
        game.pack(fill="both", expand=True)
        current["frame"] = game

    show_menu()
    root.mainloop()


if __name__ == "__main__":
    main()
