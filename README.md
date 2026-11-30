# Word Market

A tiny terminal game demo: mint words and invest in them.

## Run

Requires Python 3.

```
python3 game.py
```

## How it works

- You start with $1000. Minting a word costs $10.
- The first share of a word costs $1, the second $2, and so on.
- Mint a word, buy in cheap, and sell after others pile in.
- A bot trades randomly after each of your moves.
- Selling pays the current curve price.

## Commands

`mint WORD` · `buy WORD N` · `sell WORD N` · `wait` · `quit`

Demo only: no real money, nothing is saved.
