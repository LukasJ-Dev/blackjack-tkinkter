from blackjack_tk.models import Hand, Card


def test_ace_adjusts_down() -> None:
    h = Hand()
    h.add(Card("A", "♠"))
    h.add(Card("K", "♦"))
    h.add(Card("5", "♣"))
    assert h.total() == 16 


def test_blackjack_two_cards() -> None:
    h = Hand()
    h.add(Card("A", "♠"))
    h.add(Card("K", "♦"))
    assert h.is_blackjack()
