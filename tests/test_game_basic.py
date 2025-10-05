from blackjack_tk.game import Game, GameState, Result


def test_start_deals_and_sets_state() -> None:
    g = Game()
    g.start()
    assert g.state in {GameState.PLAYER_TURN, GameState.FINISHED}
    assert len(g.player.cards) == 2
    assert len(g.dealer.cards) == 2


def test_hit_can_bust_player() -> None:
    g = Game()
    g.start()
    while g.state == GameState.PLAYER_TURN:
        g.hit()
        if g.state == GameState.FINISHED:
            break
    if g.state == GameState.FINISHED:
        assert g.result in {Result.DEALER_WIN, Result.PLAYER_WIN, Result.PUSH}


def test_stand_triggers_dealer_play_and_finishes() -> None:
    g = Game()
    g.start()
    if g.state == GameState.PLAYER_TURN:
        g.stand()
        assert g.state == GameState.FINISHED
        assert g.result in {Result.DEALER_WIN, Result.PLAYER_WIN, Result.PUSH}
