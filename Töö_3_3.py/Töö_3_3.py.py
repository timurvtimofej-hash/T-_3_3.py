print("*** Arvu numbrid ***") # Исправили неправильную закрывающую кавычку
print()
while True:
    try:
        arv = abs(int(input("Sisesta täisarv => "))) # Добавили недостающую закрывающую скобку
        break
    except ValueError: # Добавили двоеточие после except ValueError
        print("See ei ole täisarv")
if arv == 0: # Исправили = на ==, потому что здесь сравнение
    print("Nulliga pole mõtet midagi teha")
else:
    kogus = 0
    summa = 0 # Исправили == на =, потому что здесь присваивание
    suurim = 0 # Добавили переменную для хранения самой большой цифры
    b = arv
    while b > 0:
        number = b % 10
        summa += number # Исправили =+ на +=, чтобы правильно складывать цифры
        kogus += 1
        if number > suurim: # Проверяем, больше ли текущая цифра максимальной
            suurim = number   # Сохраняем новую самую большую цифру
        b = b // 10 # Перенесли внутрь цикла, иначе возникал бесконечный цикл
    print("Arvus on", kogus, "numbrit") # Добавили запятую между переменными и текстом
    print("Numbrite summa:", summa)
    print("Suurim number:", suurim) # Выводим самую большую цифру

# Õige programmi tulemus

# *** Arvu numbrid ***

# Sisesta täisarv => tere
# See ei ole täisarv
# Sisesta täisarv => 4.5
# See ei ole täisarv
# Sisesta täisarv => 2026
# Arvus on 4 numbrit
# Numbrite summa: 10

# Lisaülesanne

#     Leia ka arvu suurim number. Kasuta sama tsüklit.

# Lisaülesande tulemus (näide)

# Sisesta täisarv => 2026
# Arvus on 4 numbrit
# Numbrite summa: 10
# Suurim number: 6

