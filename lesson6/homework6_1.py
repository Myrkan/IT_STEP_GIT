# Завдання 1
# Користувач вводить рядок англійською мовою. Порахуйте
# скільки в ньому голосних літер(aeuio)
# Виправіть помилки в коді

text = input("Введіть рядок англійською мовою: ")

count = 0
for letter in text:
    if "aeiou" in letter:
        count += 1

print(f"Кількість голосних літер: {count}")

# вот исправленное
text = input("Введіть рядок англійською мовою: ")

count = 0
vowels = "aeiou"

for letter in text:
    if letter in vowels:
        count += 1

print(f"Кількість голосних літер: {count}")

# Завдання 2
# Користувач вводить текст.
# Після чого запускається цикл і користувач вводить певне
# слово. Треба це слово в тексті замінити на верхній регістр.
# Цикл закінчується коли введено EXIT
# Приклад:
# Текст – a big red fox is eating red apple
# Слово red – a big RED fox is eating RED apple
# Слово fox – a big RED FOX is eating RED apple
# Слово EXIT – кінець програми, показати результат

text = input("Введите текст на английском: ")

while True:
    change = input("Введите слово для замены (или EXIT для выхода): ")

    if change == "EXIT":
        break

    words = text.split()
    new_words = []

    for word in words:
        if word == change:
            new_words.append(word.upper())
        else:
            new_words.append(word)

    text = " ".join(new_words)
    print(f"Текст сейчас: {text}\n")

print(f"Результат: {text}")

# Завдання 3
# Користувач вводить текст. Порахуйте скільки в ньому речень

text = input("Введите текст: ")

count = 0

for char in text:
    if char in ".!?":
        count += 1

if text.strip() == "":
    count = 0

print(f"Количество предложений: {count}")
