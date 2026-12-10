# Завдання 1
# Напишіть функцію яка виводить на екран елементи
# списку, кожен на окремому рядку та з невеликим
# відступом(4 пробіли). Перед елементами списку треба ще
# вивести певну фразу
# Якщо список порожній, то просто вивести фразу:
# Список порожній
# Параметри:
# ● list – сам список
# ● str – фраза на початку
# Можете скористатись прикладом


def show_list(items: list, heading: str):
    if len(items) == 0:
        print("Список пустой")
        return

    print(heading)

    for item in items:
        print(f"    {item}")


products = ["Молоко", "Хлеб", "Яйца", "Сыр"]
show_list(products, "Содержимое корзины")

# Завдання 2
# Напишіть функцію, яка повертає список тих імен, які
# починаються на певну літеру
# Параметри:
# ● list – список всіх імен
# ● str – літера, може бути малою
# Результат: list – список імен, які починаються на
# потрібну літеру
# Виправіть помилку в коді


# def find_names(names, letter):
#     correct_names = []
#
#     for name in range(len(names)):
#         if name[1] = letter:
#         correct_names.append(letter)
#
#     return names
#
#
# names = ["Анна", "Андрій", "Олег", "Олександр", "Марія", "Артем"]
# filtered_names = find_names("а", names)
#
# print(filtered_names)

# вот исправленный код


def find_names(names: list, letter: str) -> list:
    correct_names = []
    letter = letter.lower()

    for name in names:
        # Проверяем первую букву имени (с маленькой)
        if name[0].lower() == letter:
            correct_names.append(name)  # Добавляем само имя, а не букву

    return correct_names


names = ["Анна", "Андрій", "Олег", "Олександр", "Марія", "Артем"]
# Сначала список имён, потом буква
filtered_names = find_names(names, "а")

print(filtered_names)

# Завдання 3
# Напишіть функцію яка видаляє певний елемент зі
# списку.
# Параметри:
# ● list – список елементів
# ● str – елемент для видалення
# Функція нічого не повертає, список повинен
# змінитися за межами функції


def remove_item(items: list, target: str) -> None:
    if target in items:
        items.remove(target)


products = ["Молоко", "Хлеб", "Яйца", "Сыр"]

remove_item(products, "Яйца")

print(products)
