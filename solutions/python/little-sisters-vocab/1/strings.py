"""Functions for creating, transforming, and adding prefixes to strings."""


def add_prefix_un(word):
    """Take the given word and add the 'un' prefix."""
    # Просто складываем (конкатенируем) две строки
    return 'un' + word


def make_word_groups(vocab_words):
    """Transform a list containing a prefix and words."""
    # Первое слово в списке — это префикс
    prefix = vocab_words[0]
    
    # Создаем новый список: сначала сам префикс, затем префикс + каждое слово
    result = [prefix]
    for word in vocab_words[1:]:
        result.append(prefix + word)
        
    # Склеиваем весь список в одну строку через ' :: '
    return ' :: '.join(result)


def remove_suffix_ness(word):
    """Remove the suffix from the word while keeping spelling in mind."""
    # Отрезаем последние 4 символа ('ness') с помощью среза
    root = word[:-4]
    
    # Если оставшееся слово заканчивается на 'i', меняем её на 'y'
    if root.endswith('i'):
        return root[:-1] + 'y'
    
    return root


def adjective_to_verb(sentence, index):
    """Change the adjective within the sentence to a verb."""
    # Разбиваем предложение на список отдельных слов
    words = sentence.split()
    
    # Находим нужное слово по индексу и удаляем точку в конце, если она есть
    target_word = words[index].strip('.')
    
    # Добавляем суффикс 'en'
    return target_word + 'en'