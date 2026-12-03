# Завдання 1
# Створіть список кольорів [“black”, “yellow”, “blue”]
# ● Виведіть усі кольори(через цикл)
# ● Виведіть кольори які починаються на b
# ● Виведіть кольори де більше 5-ти літер
# ● Добавте кольори red, green, purple
# ● Зробіть усі слова в списку upper
# ● Видаліть blue
# ● Відсортуйте список в алфавітному порядку
# ● У списку що вийшов виведіть елементи у форматі:
# ○ 1. колір
# ○ 2. колір

colors = ["black", "yellow", "blue"]

# цвета через цикл
print("Все цвета:")
for color in colors:
    print(color)

# То что начинается на b
print("\nЦвета,что начинаются на 'b':")
for color in colors:
    if color.startswith("b"):
        print(color)

# больше пяти букв
print("\nЦвета в которых больше чем 5 букв:")
for color in colors:
    if len(color) > 5:
        print(color)

# добавление цветов
colors.extend(["red", "green", "purple"])
print(f"\nПосле добавления: {colors}")

# все большими буквами
colors = [color.upper() for color in colors]
print(f"После upper(): {colors}")

# удаление СИНЕГО
if "BLUE" in colors:
    colors.remove("BLUE")
print(f"После удаления  BLUE: {colors}")

# сортирование
colors.sort()
print(f"После сортирования: {colors}")

# выводим список
print("\nФинальный список:")
for i in range(len(colors)):
    print(f"{i + 1}. {colors[i]}")


# Завдання 2
# Користувач вводить слова через пропуск. Потрібно до
# кожного слова добавити ** на початку та в кінці і вивести
# результат через кому.
# Приклад: **яблуко**, **груша**, **персик**

words_input = input("Введите слова через пропуск: ")
words_list = words_input.split()

result = ""  #
counter = 0  # счетчик что бы знать какое по счету слово

for word in words_list:
    add_word = "**" + word + "**"

    # Если не 1 слово - + запятая и пробел
    if counter > 0:
        result += ", "

    result += add_word
    counter += 1  # + после каждого слова

print(result)

# Завдання 3
# Є два списки:
# ● товари – ["хліб", "молоко", "сир", "яблука", "кава"]
# ● ціни – [20.5, 28.0, 120.0, 45.3, 89.9]
# Користувач вводить назву товару, якщо такого товару
# немає, повідомити про це.
# Якщо товари є, то отримати його індекс та вивести
# відповідну ціну.
# Виправіть помилку в коді

products = ["хліб", "молоко", "сир", "яблука", "кава"]
prices = [20.5, 28.0, 120.0, 45.3, 89.9]

product = input("Введіть назву товару: ")

if product == products:
    price = prices[product]
    print(f"Ціна товару {product}: {price} грн")
else:
    print("Такого товару немає в списку.")

# вот исправленный код

products = ["хліб", "молоко", "сир", "яблука", "кава"]
prices = [20.5, 28.0, 120.0, 45.3, 89.9]

product = input("Введіть назву товару: ")

if product in products:
    ind = products.index(product)
    price = prices[ind]  # берем цены по индексу а не названию
    print(f"Ціна товару {product}: {price} грн")
else:
    print("Такого товару немає в списку.")
