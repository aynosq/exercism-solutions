"""Functions to prevent a nuclear meltdown."""


def is_criticality_balanced(temperature, neutrons_emitted):
    """Verify criticality is balanced."""
    # Возвращаем True только если выполняются ВСЕ три условия одновременно
    return (temperature < 800) and \
           (neutrons_emitted > 500) and \
           (temperature * neutrons_emitted < 500000)


def reactor_efficiency(voltage, current, theoretical_max_power):
    """Assess reactor efficiency zone."""
    # 1. Считаем произведенную мощность
    generated_power = voltage * current
    
    # 2. Вычисляем процент эффективности
    efficiency = (generated_power / theoretical_max_power) * 100
    
    # 3. Распределяем по цветовым зонам с помощью if-elif-else
    if efficiency >= 80:
        return 'green'
    elif efficiency >= 60:
        return 'orange'
    elif efficiency >= 30:
        return 'red'
    else:
        return 'black'


def fail_safe(temperature, neutrons_produced_per_second, threshold):
    """Assess and return status code for the reactor."""
    # Вычисляем текущее значение
    current_value = temperature * neutrons_produced_per_second
    
    # Проверяем условия для статусов
    if current_value < 0.9 * threshold:
        return 'LOW'
    # Если значение в пределах +/- 10% от порога (от 90% до 110% включительно)
    elif (0.9 * threshold) <= current_value <= (1.1 * threshold):
        return 'NORMAL'
    else:
        return 'DANGER'