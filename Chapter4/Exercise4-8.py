from itertools import product
from random import shuffle

suits = ["hearts", "diamonds", "clubs", "spades"]
ranks = ["A", "K", "Q", "J", "10", "9", "8", "7", "6", "5", "4", "3", "2"]
deck = list(product(suits, ranks))
print(deck)

#if you want to assign the new_deck to a variable make a copy of the original deck first and then shuffle the new variable.
shuffle(deck)
print(f"\n{deck}")
