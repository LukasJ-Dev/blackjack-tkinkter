from __future__ import annotations

import tkinter as tk
from tkinter import ttk


class MenuFrame(ttk.Frame):
    def __init__(self, master: tk.Misc, on_new_game: callable, **kwargs):
        super().__init__(master, padding=16, **kwargs)

        title = ttk.Label(self, text="Blackjack", font=("Segoe UI", 20, "bold"))
        title.pack(pady=10)

        new_game_btn = ttk.Button(self, text="New Game", command=on_new_game)
        new_game_btn.pack(fill="x", pady=6)

        quit_btn = ttk.Button(self, text="Quit", command=self._quit)
        quit_btn.pack(fill="x", pady=6)

        new_game_btn.focus_set()

    def _quit(self) -> None:
        self.winfo_toplevel().destroy()
