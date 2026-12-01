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

##
