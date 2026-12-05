# Завдання 1
# Напишіть програму для роботи онлайн магазину.
# Товари:
# ● подушка – 650 грн
# ● ковдра – 1700 грн
# ● лампа – 500 грн
# ● брелок – 60 грн
# Меню дій:
# ● додати товар
# ● видалити товар
# ● очистити кошик
# ● показати вміст кошики та суму покупки
# ● вихід
#
# Користувачу показується меню один раз на початку
# програми
# Користувач вибирає номер дії після чого за потреби
# вводить назву товару то його кількість
# У випадку неправильно введених даних повідомити про
# це та повернутись до вибору номера дії
# Створіть для кожного товару змінну з кількістю цього
# товару у кошику для подальшої роботи

PILLOW = 650
BLANKET = 1700
LAMP = 500
KEYCHAIN = 60

# переменные с количеством каждого товара в корзине
pil = 0
bla = 0
lam = 0
key = 0

print("Меню действий:")
print("добавить товар: 1")
print("удалить товар: 2")
print("очистить корзину: 3")
print("показать содержимое корзины и сумму покупки: 4")
print("выход: 5")

while True:
    command = int(input("Выберите номер команды от 1 до 5: "))

    if command == 1:
        answer = input("Введите название товара: ")
        if (
            answer != "подушка"
            and answer != "одеяло"
            and answer != "лампа"
            and answer != "брелок"
        ):
            print("Такого товара нет в магазине")
        else:
            count = int(input("Введите количество: "))
            if answer == "подушка":
                pil = pil + count
            elif answer == "одеяло":
                bla = bla + count
            elif answer == "лампа":
                lam = lam + count
            else:
                key = key + count
            print("Товар добавлен в корзину")

    if command == 2:
        answer = input("Введите название товара: ")
        if (
            answer != "подушка"
            and answer != "одеяло"
            and answer != "лампа"
            and answer != "брелок"
        ):
            print("Такого товара нет в магазине")
        else:
            count = int(input("Введите количество: "))
            if answer == "подушка" and pil >= count:
                pil = pil - count
                print("Товар удалён из корзины")
            elif answer == "одеяло" and bla >= count:
                bla = bla - count
                print("Товар удалён из корзины")
            elif answer == "лампа" and lam >= count:
                lam = lam - count
                print("Товар удалён из корзины")
            elif answer == "брелок" and key >= count:
                key = key - count
                print("Товар удалён из корзины")
            else:
                print("Столько этого товара нет в корзине")

    if command == 3:
        pil = 0
        bla = 0
        lam = 0
        key = 0
        print("Корзина полностью очищена")

    if command == 4:
        amount = pil * PILLOW + bla * BLANKET + lam * LAMP + key * KEYCHAIN

        cart = ""
        if pil > 0:
            cart = cart + f"подушка x{pil}, "
        if bla > 0:
            cart = cart + f"одеяло x{bla}, "
        if lam > 0:
            cart = cart + f"лампа x{lam}, "
        if key > 0:
            cart = cart + f"брелок x{key}, "
        if cart == "":
            cart = "корзина пуста"

        print(f"Вот содержимое корзины: {cart}\nСумма покупки: {amount}")

    if command == 5:
        print("Программа завершена")
        break
