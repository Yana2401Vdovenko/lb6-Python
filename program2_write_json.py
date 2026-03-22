import urllib.parse
import pyperclip

# Ввід посилання
url = input("Вставте закодоване посилання: ")

# Декодування
decoded_url = urllib.parse.unquote(url)

print("\nДекодоване посилання:")
print(decoded_url)

# Копіювання в буфер
pyperclip.copy(decoded_url)

print("\nПосилання скопійовано в буфер обміну!")