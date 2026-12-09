# Завдання 1
# Користувач вводить слово та індекс. Замініть символ під
# цим індексом на *. Скористайтесь зрізами
# Приклади:
# hello 1 – h*llo
# hello 2 – he*lo

word = input("Введите слово: ")
change = input("Под каким индексом заменить (введите цифру): ")

index = int(change)

if 0 <= index < len(word):
    new_word = word[:index] + "*" + word[index + 1 :]
    print(new_word)
else:
    print("Ошибка: индекс вне диапазона слова.")

# Завдання 2
# Користувач вводить слово. Зробіть першу та останню
# літеру великою. Виправіть помилку в коді

word = input("Введіть слово: ")

result = word[0].isupper() + word + word[-1].isupper()

print(result)

# вот исправленный код

word = input("Введіть слово: ")

result = word[0].upper() + word[1:-1] + word[-1].upper()

print(result)

# Завдання 3
# Користувач вводить слова, поки не введе END. Виведіть в
# кінці ті слова, які починаються і закінчуються на одну і ту
# саму літеру(регістр не важливий).
# Приклади: око, дід, Ротор, Ангора

words = []

while True:
    word = input("Введите слово (или END для завершения): ")

    if word == "END":
        break

    words.append(word)

matching = []
for word in words:
    if word[0].lower() == word[-1].lower():
        matching.append(word)

print("Слова, начинающиеся и заканчивающиеся на одну букву:")
for word in matching:
    print(word)
