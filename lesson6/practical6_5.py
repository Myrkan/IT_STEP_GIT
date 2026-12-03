# Завдання 1
# Є список з іменами. Видаліть лишні пробіли і
# переведіть їх у формат “Прізвище Ім’я”

bad_names = [
    " іванов пЕТРО",
    "сидорЕНКО марія ",
    " Коваленко    АНДРІЙ",
    " мИХАЙЛЕНКО оЛЕНА   ",
]

corrected_names = []

for name in bad_names:
    surname, first_name = name.strip().split()

    corrected = surname.capitalize() + " " + first_name.capitalize()
    corrected_names.append(corrected)

print(corrected_names)

# Завдання 2
# Є список який потенційно містить номери
# банківських карток. Для кожного елемента списку:
# ● видаліть усі пробіли та дефіси
# ● якщо рядок складається не з цифр або містить не 16 символів – видаліть
# ● створіть новий список куди добавте замасковані
# номери(лишаєте лише перші та останні 4 цифри а
# решту замінити на *, приклад 1234********7896

bad_passwords = [
    "1234 5678 9012 3456",
    " 4444-3333-2222-1111",
    "abcd efgh ijkl mnop",
    "000011112222333",
    "9999-8888-7777-6666",
    "1111 2222 3333 4444 extra",
    "5555-6666-7777-8888",
]

hidden_passwords = []

for card in bad_passwords:
    card = card.replace(" ", "")
    card = card.replace("-", "")

    if not card.isdigit():
        continue

    if len(card) != 16:
        continue

    # 8 звёздочек (16 - 4 - 4 = 8)
    masked = card[:4] + "********" + card[-4:]
    hidden_passwords.append(masked)

print(hidden_passwords)

#
# Завдання 3
# Створіть систему з роботою даними студентів. Кожен
# студент має: ім’я, прізвище, вік, спеціальність, та список
# оцінок
# Додайте такий функціонал:
# 1. додати нового студента
# 2. переглянути всіх студентів
# 3. знайти студента за прізвищем
# 4. додати оцінку студенту
# 5. показати середній бал студента
# 6. видалити студента
# 7. вихід

# https://chatgpt.com/g/g-p-6ae320f0a0048191977c44dcceea29b9-student-helper2/shared/c/6b11bf99-3f6c-83eb-a62d-095e057ac3ee?owner_user_id=user-HqR3vkQalIlVVhACbzQrMvHo

first_names = ["Виталик", "Мария"]
surnames = ["Иванов", "Грацук"]
ages = [19, 20]
specialties = ["Информация", "Математика"]
grades = [[90, 85, 78], []]

while True:
    print()
    print("=== Меню ===")
    print("1 - додати нового студента")
    print("2 - переглянути всіх студентів")
    print("3 - знайти студента за прізвищем")
    print("4 - додати оцінку студенту")
    print("5 - показати середній бал студента")
    print("6 - видалити студента")
    print("7 - вихід")

    choice = input("Выберите действие (1-7): ").strip()

    # 1 Добавить студента
    if choice == "1":
        first_name = input("Введите имя: ").strip()
        surname = input("Введите фамилию: ").strip()
        age = int(input("Введите возраст: "))
        specialty = input("Введите специальность: ").strip()

        first_names.append(first_name)
        surnames.append(surname)
        ages.append(age)
        specialties.append(specialty)
        grades.append([])
        print("Студент добавлен")

    # 2 Посмотреть всех
    elif choice == "2":
        if len(first_names) == 0:
            print("Список студентов пуст")
        else:
            for i in range(len(first_names)):
                print(
                    f"{surnames[i]} {first_names[i]}, {ages[i]} лет,"
                    f"{specialties[i]}, оценки: {grades[i]}"
                )

    # 3 Найти по фамилии
    elif choice == "3":
        surname = input("Введите фамилию: ").strip().capitalize()
        found_indexes = []
        for i in range(len(surnames)):
            if surnames[i] == surname:
                found_indexes.append(i)

        if len(found_indexes) == 0:
            print("Студента с такой фамилией не найдено")
        else:
            for i in found_indexes:
                print(
                    f"{surnames[i]} {first_names[i]}, {ages[i]} лет, "
                    f"{specialties[i]}, оценки: {grades[i]}"
                )

    # 4 Добавить оценку
    elif choice == "4":
        # сначала поиск
        surname = input("Введите фамилию студента: ").strip().capitalize()
        found_indexes = []
        for i in range(len(surnames)):
            if surnames[i] == surname:
                found_indexes.append(i)

        if len(found_indexes) == 0:
            print("Студент не найден")
        else:
            grade = int(input("Введите оценку: "))
            grades[found_indexes[0]].append(grade)
            print("Оценку добавлено")

    # 5 Средний балл
    elif choice == "5":
        # опять сначала поиск
        surname = input("Введите фамилию студента: ").strip().capitalize()
        found_indexes = []
        for i in range(len(surnames)):
            if surnames[i] == surname:
                found_indexes.append(i)

        if len(found_indexes) == 0:
            print("Студент не найден.")
        else:
            student_grades = grades[found_indexes[0]]
            if len(student_grades) == 0:
                print("У студента еще нет оценок.")
            else:
                average = sum(student_grades) / len(student_grades)
                print(f"Средний балл: {round(average, 2)}")

    # 6 удалить студента
    elif choice == "6":
        surname = (
            input("Введите фамилию студента, которого удалить: ").strip().capitalize()
        )
        deleted = False
        for i in range(len(surnames)):
            if surnames[i] == surname:
                first_names.pop(i)
                surnames.pop(i)
                ages.pop(i)
                specialties.pop(i)
                grades.pop(i)
                print("Студент удален")
                deleted = True
                break

        if not deleted:
            print("Студента с такой фамилией не найдено.")

    # 7 Выход
    elif choice == "7":
        print("Пока")
        break

    else:
        print("Нет такого действия, попробуйте еще раз.")
