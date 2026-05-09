# DeckFile1.py
import random

class Deck:
    """
    Simple deck of cards expanded to the tarot by adding the Page and Major Arcana. 

    suit:
        0 – Major Arcana only
        1 – Minor Arcana only
        2 – Both (Major + Minor, 78 cards)
    """

    def __init__(self, suit):
        self.suits = ["H", "D", "C", "S"]
        # Minor‑arcana ranks – Page (P) is inserted between 10 and Jack
        self.ranks = ["2", "3", "4", "5", "6", "7", "8", "9", "10",
                      "P", "J", "Q", "K", "A"]
        self.deck = []

        if suit == 0:                    # Major Arcana only
            self.deck = ["Major Arcana " + str(i) for i in range(1, 23)]
        elif suit == 1:                  # Minor Arcana only
            for s in self.suits:
                for r in self.ranks:
                    self.deck.append(r + s)
        elif suit == 2:                  # Major + Minor (full tarot)
            self.deck = ["Major Arcana " + str(i) for i in range(1, 23)]
            for s in self.suits:
                for r in self.ranks:
                    self.deck.append(r + s)
        else:
            raise ValueError("Invalid suit value – use 0, 1, or 2")

        self.shuffle()

    def shuffle(self):
        random.shuffle(self.deck)

    def deal(self):
        """Deals a card from the deck – returns None when empty."""
        return self.deck.pop() if self.deck else None
