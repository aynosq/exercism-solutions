"""Functions to help edit essay homework using string manipulation."""


def capitalize_title(title):
    """Convert the first letter of each word in the title to uppercase if needed."""
    # Метод .title() автоматически делает первую букву каждого слова заглавной
    return title.title()


def check_sentence_ending(sentence):
    """Check the ending of the sentence to verify that a period is present."""
    # Метод .endswith() проверяет, заканчивается ли строка на указанный символ
    return sentence.endswith('.')


def clean_up_spacing(sentence):
    """Trim any leading or trailing whitespace from the sentence."""
    # Метод .strip() удаляет все лишние пробелы в начале и в конце строки
    return sentence.strip()


def replace_word_choice(sentence, old_word, new_word):
    """Replace a word in the provided sentence with a new one."""
    # Метод .replace() находит старое слово и меняет его на новое
    return sentence.replace(old_word, new_word)