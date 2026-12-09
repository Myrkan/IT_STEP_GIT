# Завдання 1
# Напишіть функцію яка виводить на екран цитати(на
# трьох рядках з лапками)
# “Don't let the noise of others' opinions
# drown out your own inner voice.”
# Steve Job
# Використовуючи цю функцію виведіть цитати 3 рази


def quote():
    print("\"Don't let the noise of others' opinions")
    print('drown out your own inner voice."')
    print("Steve Jobs")
    print()


quote()
quote()
quote()

# Завдання 2
# Напишіть функцію, яка розраховує вартість доставки
# Параметри: вартість замовлення
# Логіка:
# ● якщо вартість замовлення більше 1000 грн –
# доставка безкоштовна
# ● якщо менше – доставка 80 грн
# Результат: число, вартість доставки
# Розставте рядки коду у правильному порядку


def calculate_delivery(order_price):
    if order_price >= 1000:
        result = 0
    else:
        result = 80

    return result


delivery = calculate_delivery(1500)
print(delivery)


# Завдання 3
# Напишіть функцію, яка просить користувача ввести
# додатнє число(вік, вартість тощо). Якщо користувач
# вводить від’ємне число, то продовжувати запитувати
# Параметри: текст підказки(можете використати його у
# функції input)
# Результат: число, додатнє число, яке ввів користувач
# Є код, який використовує цю функцію, використайте
# його для перевірки


def get_positive_number(prompt):
    while True:
        user_input = input(prompt)
        if "-" in user_input:
            print("Число должно быть положительным. Попробуйте еще раз.")
            continue

        number = int(user_input)

        if number > 0:
            return number
        print("Число должно быть больше 0. Попробуйте еще раз.")


age = get_positive_number("Введите ваш возраст: ")
print("Вам:", age, "лет")

# Завдання 4
# Використовуючи функції з завдання 2 та завдання 3,
# напишіть таку програму
# Користувач вводить вартість замовлення(якщо число
# від’ємне, то запитати ще раз)
# Виведіть ціну доставки та загальну ціну до сплати


def get_positive_number(prompt):
    while True:
        user_input = input(prompt)
        if "-" in user_input:
            print("Число должно быть положительным. Попробуйте еще раз.")
            continue

        number = int(user_input)

        if number > 0:
            return number
        print("Число должно быть больше 0. Попробуйте еще раз.")


def calculate_delivery(order_price):
    if order_price >= 1000:
        result = 0
    else:
        result = 80

    return result


order_price = get_positive_number("Введите стоимость заказа: ")
delivery = calculate_delivery(order_price)
total = order_price + delivery

print("Стоимость доставки:", delivery)
print("Итого к оплате:", total)


# Завдання 5
# Напишіть функцію, яка відображає горизонтальну або
# вертикальну лінію.
# Параметри:
# ● int - довжина лінії
# ● str - символ для заповнення
# ● bool - логічна змінна(назвіть її is_horizontal) чи
# робити лінію горизонтальною
# Приклад роботи:
# ● ім’я_функції(7, “*”, True) – горизонтальна лінія з
# семи зірочок
# ● ім’я_функції(5, “|”, False) – вертикальна лінія з 5 паличок


def draw_line(length, symbol, is_horizontal):
    if length <= 0:
        return

    if is_horizontal:
        print(symbol * length)
    else:
        for _ in range(length):
            print(symbol)


draw_line(7, "*", True)
draw_line(5, "|", False)
