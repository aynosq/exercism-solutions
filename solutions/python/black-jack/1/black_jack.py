"""Functions to help play and score a game of blackjack.

How to play blackjack:    https://bicyclecards.com/how-to-play/blackjack/
"Standard" playing cards: https://en.wikipedia.org/wiki/Standard_52-card_deck
"""

def value_of_card(card):
    """Determine the scoring value of a card."""
    # Если карта — картинка, её ценность 10
    if card in ['J', 'Q', 'K']:
        return 10
    # Если туз, ценность 1 (по условию этой функции)
    if card == 'A':
        return 1
    # Для всех остальных карт ('2'-'10') превращаем строку в число
    return int(card)


def higher_card(card_one, card_two):
    """Determine which card has a higher value in the hand."""
    val1 = value_of_card(card_one)
    val2 = value_of_card(card_two)
    
    if val1 > val2:
        return card_one
    elif val2 > val1:
        return card_two
    # Если значения равны, возвращаем обе карты (в виде кортежа)
    return card_one, card_two


def value_of_ace(card_one, card_two):
    """Calculate the most advantageous value for an upcoming ace card."""
    # В руке туз считается за 11
    val1 = 11 if card_one == 'A' else value_of_card(card_one)
    val2 = 11 if card_two == 'A' else value_of_card(card_two)
    
    # Если текущая сумма + 11 не превышает 21, туз будет равен 11. Иначе 1.
    if val1 + val2 + 11 <= 21:
        return 11
    return 1


def is_blackjack(card_one, card_two):
    """Determine if the hand is a 'natural' or 'blackjack'."""
    # Блэкджек — это комбинация туза и любой карты стоимостью 10
    ten_value_cards = ['10', 'J', 'Q', 'K']
    
    has_ace = card_one == 'A' or card_two == 'A'
    has_ten = card_one in ten_value_cards or card_two in ten_value_cards
    
    return has_ace and has_ten


def can_split_pairs(card_one, card_two):
    """Determine if a player can split their hand into two hands."""
    # Разделить можно, если ценность карт одинакова (например, 'Q' и 'K' обе равны 10)
    return value_of_card(card_one) == value_of_card(card_two)


def can_double_down(card_one, card_two):
    """Determine if a blackjack player can place a double down bet."""
    # Удвоить можно только если сумма очков равна 9, 10 или 11
    total = value_of_card(card_one) + value_of_card(card_two)
    return total in [9, 10, 11]