from __future__ import annotations

from dataclasses import dataclass
from random import shuffle
from typing import List, Sequence


SUITS: Sequence[str] = ("♠", "♥", "♦", "♣")
RANKS: Sequence[str] = ("A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K")
RANK_VALUES: dict[str, int] = {
    "A": 11,
    "2": 2,
    "3": 3,
    "4": 4,
    "5": 5,
    "6": 6,
    "7": 7,
    "8": 8,
    "9": 9,
    "10": 10,
    "J": 10,
    "Q": 10,
    "K": 10,
}


@dataclass(frozen=True)
class Card:
    rank: str
    suit: str

    def __str__(self) -> str:
        return f"{self.rank}{self.suit}"


class Deck:
    def __init__(self) -> None:
        self._cards: List[Card] = [Card(rank, suit) for suit in SUITS for rank in RANKS]
        shuffle(self._cards)

    def draw(self) -> Card:
        if not self._cards:
            raise IndexError("Deck is empty")
        return self._cards.pop()

    def __len__(self) -> int:
        return len(self._cards)


class Hand:
    def __init__(self) -> None:
        self.cards: List[Card] = []

    def add(self, card: Card) -> None:
        self.cards.append(card)

    def total(self) -> int:
        total = sum(RANK_VALUES[c.rank] for c in self.cards)
        aces = sum(1 for c in self.cards if c.rank == "A")
        while total > 21 and aces > 0:
            total -= 10
            aces -= 1
        return total

    def is_blackjack(self) -> bool:
        return len(self.cards) == 2 and self.total() == 21

    def is_busted(self) -> bool:
        return self.total() > 21
