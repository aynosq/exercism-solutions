"""Functions for tracking poker hands and assorted card tasks.

Python list documentation: https://docs.python.org/3/tutorial/datastructures.html
"""


def get_rounds(number):
    """Create a list containing the current and next two round numbers."""
    # Создаем список из трех элементов, прибавляя 1 и 2 к текущему раунду
    return [number, number + 1, number + 2]


def concatenate_rounds(rounds_1, rounds_2):
    """Concatenate two lists of round numbers."""
    # В Python списки можно просто складывать плюсом
    return rounds_1 + rounds_2


def list_contains_round(rounds, number):
    """Check if the list of rounds contains the specified number."""
    # Оператор 'in' проверяет, есть ли элемент внутри списка
    return number in rounds


def card_average(hand):
    """Calculate and returns the average card value from the list."""
    # sum() считает сумму всех элементов, len() возвращает их количество
    return sum(hand) / len(hand)


def approx_average_is_average(hand):
    """Return if the (average of first and last card values) OR ('middle' card) == calculated average."""
    # Считаем настоящее среднее значение
    actual_average = card_average(hand)
    
    # Считаем среднее между первой (индекс 0) и последней (индекс -1) картой
    first_last_average = (hand[0] + hand[-1]) / 2
    
    # Находим индекс карты прямо посередине списка (деление нацело)
    middle_index = len(hand) // 2
    middle_card = hand[middle_index]
    
    # Проверяем, совпадает ли настоящее среднее с одним из "примерных"
    return (actual_average == first_last_average) or (actual_average == middle_card)


def average_even_is_average_odd(hand):
    """Return if the (average of even indexed card values) == (average of odd indexed card values)."""
    # Срезы [старт:стоп:шаг]. 
    # [0::2] берет элементы с индексами 0, 2, 4 (четные)
    # [1::2] берет элементы с индексами 1, 3, 5 (нечетные)
    even_cards = hand[0::2]
    odd_cards = hand[1::2]
    
    return card_average(even_cards) == card_average(odd_cards)


def maybe_double_last(hand):
    """Multiply a Jack card value in the last index position by 2."""
    # Если последняя карта (индекс -1) равна 11 (Валет), умножаем её на 2
    if hand[-1] == 11:
        hand[-1] *= 2
        
    return hand