import random

def create_deck():
    suits = ['Hearts', 'Diamonds', 'Clubs', 'Spades']
    ranks = ['2', '3', '4', '5', '6', '7', '8', '9', '10', 'J', 'Q', 'K', 'A']
    return [f"{rank} of {suit}" for suit in suits for rank in ranks]

def shuffle_deck(deck):
    random.shuffle(deck)
    return deck


deck = create_deck()
shuffled_deck = shuffle_deck(deck)


for card in shuffled_deck:
    print(card)
