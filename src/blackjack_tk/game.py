from __future__ import annotations

from enum import Enum, auto

from .models import Deck, Hand


class GameState(Enum):
    NOT_STARTED = auto()
    PLAYER_TURN = auto()
    DEALER_TURN = auto()
    FINISHED = auto()


class Result(Enum):
    PUSH = auto()
    PLAYER_WIN = auto()
    DEALER_WIN = auto()


class Game:
    def __init__(self) -> None:
        self.deck = Deck()
        self.player = Hand()
        self.dealer = Hand()
        self.state = GameState.NOT_STARTED
        self.result: Result | None = None

    def start(self) -> None:
        self.deck = Deck()
        self.player = Hand()
        self.dealer = Hand()
        self.result = None
        self.state = GameState.PLAYER_TURN

        self.player.add(self.deck.draw())
        self.dealer.add(self.deck.draw())
        self.player.add(self.deck.draw())
        self.dealer.add(self.deck.draw())

        if self.player.is_blackjack() or self.dealer.is_blackjack():
            self._finalize()

    def hit(self) -> None:
        if self.state != GameState.PLAYER_TURN:
            return
        self.player.add(self.deck.draw())
        if self.player.is_busted():
            self.state = GameState.FINISHED
            self.result = Result.DEALER_WIN

    def stand(self) -> None:
        if self.state != GameState.PLAYER_TURN:
            return
        self.state = GameState.DEALER_TURN
        self._dealer_play()
        self._finalize()

    def _dealer_play(self) -> None:
        while self.dealer.total() < 17:
            self.dealer.add(self.deck.draw())

    def _finalize(self) -> None:
        self.state = GameState.FINISHED
        player_total = self.player.total()
        dealer_total = self.dealer.total()

        if self.player.is_busted():
            self.result = Result.DEALER_WIN
            return
        if self.dealer.is_busted():
            self.result = Result.PLAYER_WIN
            return
        if player_total > dealer_total:
            self.result = Result.PLAYER_WIN
            return
        if dealer_total > player_total:
            self.result = Result.DEALER_WIN
            return
        self.result = Result.PUSH
