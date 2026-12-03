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
