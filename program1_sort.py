# program1_sort.py

def custom_sort(lst):
    def sort_key(word):
        # Переводимо слово в нижній регістр
        w = word.lower()

        # Перевірка: українська чи латиниця
        if 'а' <= w[0] <= 'я' or w[0] in ['і', 'ї', 'є']:
            return (0, w)  # українські спочатку
        else:
            return (1, w)  # потім латиниця

    return sorted(lst, key=sort_key)


# Список (не менше 10)
my_list = [
    'English',
    'інформація',
    'android',
    'Windows',
    'Добрий день',
    'матриця',
    'актова зала',
    'біоресурси',
    'єдиний',
    'кава',
    'Ідея',
    'Apple'
]

print("Заданий список:")
print(my_list)

sorted_list = custom_sort(my_list)

print("\nВідсортований список:")
print(sorted_list)