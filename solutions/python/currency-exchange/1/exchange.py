"""Functions for calculating steps in exchanging currency.

Python numbers documentation: https://docs.python.org/3/library/stdtypes.html#numeric-types-int-float-complex

Overview of exchanging currency when travelling: https://www.compareremit.com/money-transfer-tips/guide-to-exchanging-currency-for-overseas-travel/
"""

def exchange_money(budget, exchange_rate):
    """Calculate estimated value after exchange."""
    # Обычное деление (возвращает точное значение)
    return budget / exchange_rate


def get_change(budget, exchanging_value):
    """Calculate currency left after an exchange."""
    # Вычитание
    return budget - exchanging_value


def get_value_of_bills(denomination, number_of_bills):
    """Calculate the total value of currency at current denomination."""
    # Умножение
    return denomination * number_of_bills


def get_number_of_bills(amount, denomination):
    """Calculate the number of currency units (bills) within the amount."""
    # Деление нацело (отбрасывает дробную часть). 
    # Оборачиваем в int(), чтобы гарантированно вернуть целое число купюр.
    return int(amount // denomination)


def get_leftover_of_bills(amount, denomination):
    """Calculate leftover amount after exchanging into bills."""
    # Оператор %, который возвращает остаток от деления
    return amount % denomination


def exchangeable_value(budget, exchange_rate, spread, denomination):
    """Calculate the maximum value of the new currency."""
    # 1. Считаем реальный курс с учетом комиссии (spread)
    actual_rate = exchange_rate * (1 + (spread / 100))
    
    # 2. Считаем, сколько всего денег мы получим по этому курсу
    total_new_currency = budget / actual_rate
    
    # 3. Считаем, сколько целых купюр (denomination) влезет в эту сумму
    number_of_bills = int(total_new_currency // denomination)
    
    # 4. Умножаем количество купюр на их номинал, чтобы получить итоговую сумму
    return number_of_bills * denomination