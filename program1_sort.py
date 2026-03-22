import re

# Український алфавіт (у правильному порядку)
ukrainian_alphabet = 'абвгґдеєжзиіїйклмнопрстуфхцчшщьюя'

def custom_sort_key(word):
    word_lower = word.lower()

    # Перевірка: українське слово чи латиниця
    if all(char in ukrainian_alphabet for char in word_lower if char.isalpha()):
        priority = 0
        alphabet = ukrainian_alphabet
    else:
        priority = 1
        alphabet = 'abcdefghijklmnopqrstuvwxyz'

    # Формуємо ключ сортування
    return (priority, [alphabet.index(char) if char in alphabet else -1 for char in word_lower])

# Читання файлу
with open('text.txt', 'r', encoding='utf-8') as file:
    text = file.read()

print("=== ОРИГІНАЛЬНИЙ ТЕКСТ ===")
print(text)

# Витягуємо слова
words = re.findall(r'\b\w+\b', text)

# Сортування
sorted_words = sorted(words, key=custom_sort_key)

print("\n=== ВІДСОРТОВАНІ СЛОВА ===")
print(sorted_words)