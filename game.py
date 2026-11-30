"""Word Market: mint words, buy in early, sell when they blow up."""
import random

MINT_FEE = 10
cash = {"you": 1000, "bot": 5000}
words = {}  # word -> {player: shares}


def supply(word):
    return sum(words[word].values())


def cost(start, n):
    """Price of n shares above supply `start`. Share k costs $k."""
    return sum(range(start + 1, start + n + 1))


def mint(player, word):
    if word in words:
        raise ValueError("already minted")
    if cash[player] < MINT_FEE:
        raise ValueError("not enough cash")
    cash[player] -= MINT_FEE
    words[word] = {}


def buy(player, word, n):
    price = cost(supply(word), n)
    if price > cash[player]:
        raise ValueError(f"costs ${price}, you have ${cash[player]}")
    cash[player] -= price
    words[word][player] = words[word].get(player, 0) + n


def sell(player, word, n):
    if n > words[word].get(player, 0):
        raise ValueError("you don't own that many")
    cash[player] += cost(supply(word) - n, n)
    words[word][player] -= n


def bot_turn():
    """The bot randomly buys or sells one word."""
    if not words:
        return
    word = random.choice(list(words))
    owned = words[word].get("bot", 0)
    if owned and random.random() < 0.3:
        n = random.randint(1, owned)
        sell("bot", word, n)
        print(f"bot sold {n} {word}")
    else:
        n = random.randint(1, 10)
        if cost(supply(word), n) <= cash["bot"]:
            buy("bot", word, n)
            print(f"bot bought {n} {word}")


def show():
    print(f"cash: ${cash['you']}")
    for word, holders in words.items():
        print(f"  {word}: next share ${supply(word) + 1}, you own {holders.get('you', 0)}")


HELP = "commands: mint WORD | buy WORD N | sell WORD N | wait | quit"


def main():
    print(f"WORD MARKET (minting costs ${MINT_FEE})\n{HELP}")
    while True:
        try:
            args = input("> ").lower().split()
        except (EOFError, KeyboardInterrupt):
            break
        try:
            cmd = args[0] if args else ""
            if cmd == "quit":
                break
            elif cmd == "mint" and len(args) == 2:
                mint("you", args[1])
            elif (cmd in ("buy", "sell") and len(args) == 3 and args[1] in words
                    and args[2].isdecimal() and int(args[2]) > 0):
                (buy if cmd == "buy" else sell)("you", args[1], int(args[2]))
            elif args != ["wait"]:
                print(HELP)
                continue
        except ValueError as e:
            print(e)
            continue
        bot_turn()
        show()


if __name__ == "__main__":
    main()
