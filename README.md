# Blackjack (Tkinter)

A simple Blackjack game with a Tkinter UI.

## Requirements

-   Python 3.12+

## Quick start (no install)

Run with the provided launcher (auto-creates venv and runs the app):
Run the powershell script

```powershell
powershell -ExecutionPolicy Bypass -File .\run.ps1
```

or double click on the `run.ps1` file.

## Setup (Windows)

This project uses venv and has a pyproject.toml file.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -e .[dev]
```

## Run

Because the project uses pyproject.toml you run python-m blackjack_tk.app which will run the `src/blackjack_tk/app.py`

```powershell
python -m blackjack_tk.app
```

-   Menu: New Game, Quit
-   In game: Hit, Stand, Play Again, Back to Menu

## How to play (rules)

-   Goal: be closer to 21 than the dealer without going over 21.
-   Card values: 2–10, J/Q/K = 10, A = 1 or 11.
-   Start: you get 2 cards, dealer gets 2.
-   Your turn: Hit or Stand. If you exceed 21, you lose immediately.
-   Dealer’s turn: after you Stand, dealer reveals and draws until total ≥ 17.
-   Result: if dealer busts, you win, otherwise higher total wins, equal -> push.

## Project structure

```
src/
  blackjack_tk/
    app.py            # app entry (Tk root + view switching)
    views/
      menu.py         # main menu UI
      game.py         # game screen UI (uses engine)
    game.py           # game engine (logic only)
    models.py         # Card/Deck/Hand (ace handling)
```

`app.py` is the app entry with the tk root. It can render either `views/menu.py` or `views/game.py`.
`views/game.py` is the game view where it renders the hit and stand button and the dealers and players cards.
`game.py` and `model.py` handles the game logic and there is no tkinkter in those files. `model.py` handles card, deck and hand. `game.py` handles the game logic and game state.

## Development

Tools are configured in `pyproject.toml`.

```powershell
ruff check .         # lint
black .              # format
mypy                 # type check
pytest               # tests
```

## Devops

This project also have unit tests using pytest and a ci pipeline.
