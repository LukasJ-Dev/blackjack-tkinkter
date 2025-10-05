from __future__ import annotations

import tkinter as tk
from tkinter import ttk

from ..game import Game, GameState, Result


class GameFrame(ttk.Frame):
    def __init__(self, master: tk.Misc, on_back_to_menu: callable, **kwargs):
        super().__init__(master, padding=16, **kwargs)

        self.on_back_to_menu = on_back_to_menu
        self.game = Game()

        header = ttk.Label(self, text="Blackjack", font=("Segoe UI", 16, "bold"))
        header.pack(pady=8)

        table = ttk.Frame(self)
        table.pack(fill="both", expand=True, pady=8)

        dealer_lbl = ttk.Label(table, text="Dealer:")
        dealer_lbl.grid(row=0, column=0, sticky="w", padx=6, pady=4)
        self.dealer_area = ttk.Label(table, text="")
        self.dealer_area.grid(row=0, column=1, sticky="w", padx=6, pady=4)

        player_lbl = ttk.Label(table, text="Player:")
        player_lbl.grid(row=1, column=0, sticky="w", padx=6, pady=4)
        self.player_area = ttk.Label(table, text="")
        self.player_area.grid(row=1, column=1, sticky="w", padx=6, pady=4)

        self.status = ttk.Label(self, text="")
        self.status.pack(pady=4)

        controls = ttk.Frame(self)
        controls.pack(fill="x", pady=8)

        self.hit_btn = ttk.Button(controls, text="Hit", command=self._on_hit)
        self.hit_btn.pack(side="left", padx=4)

        self.stand_btn = ttk.Button(controls, text="Stand", command=self._on_stand)
        self.stand_btn.pack(side="left", padx=4)

        back_btn = ttk.Button(controls, text="Back to Menu", command=self.on_back_to_menu)
        back_btn.pack(side="right", padx=4)

        self.again_btn = ttk.Button(controls, text="Play Again", command=self._start_game)
        self.again_btn.pack(side="right", padx=4)

        self._start_game()

    def _start_game(self) -> None:
        self.game.start()
        self._render()

    def _card_list_text(self, cards) -> str:
        return " ".join(str(c) for c in cards)

    def _render(self) -> None:
        show_dealer_full = self.game.state in {GameState.DEALER_TURN, GameState.FINISHED}
        if show_dealer_full:
            dealer_text = f"{self._card_list_text(self.game.dealer.cards)}  (Total: {self.game.dealer.total()})"
        else:
            if self.game.dealer.cards:
                dealer_text = f"{self.game.dealer.cards[0]}  [hidden]"
            else:
                dealer_text = ""
        player_text = f"{self._card_list_text(self.game.player.cards)}  (Total: {self.game.player.total()})"

        self.dealer_area.config(text=dealer_text)
        self.player_area.config(text=player_text)

        if self.game.state == GameState.PLAYER_TURN:
            self.status.config(text="Your turn")
            self.hit_btn.state(["!disabled"]) 
            self.stand_btn.state(["!disabled"]) 
            self.again_btn.state(["disabled"]) 
        elif self.game.state == GameState.DEALER_TURN:
            self.status.config(text="Dealer's turn")
            self.hit_btn.state(["disabled"]) 
            self.stand_btn.state(["disabled"]) 
            self.again_btn.state(["disabled"]) 
        else:
            result_text = {
                Result.PLAYER_WIN: "You win!",
                Result.DEALER_WIN: "Dealer wins.",
                Result.PUSH: "Push (tie).",
                None: "Finished.",
            }[self.game.result]
            self.status.config(text=result_text)
            self.hit_btn.state(["disabled"]) 
            self.stand_btn.state(["disabled"]) 
            self.again_btn.state(["!disabled"]) 

    def _on_hit(self) -> None:
        if self.game.state != GameState.PLAYER_TURN:
            return
        self.game.hit()
        self._render()

    def _on_stand(self) -> None:
        if self.game.state != GameState.PLAYER_TURN:
            return
        self.game.stand()
        self._render()
