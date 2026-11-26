import random
while True:
    cube1 = random.randint(1,6)
    cube2 = random.randint(1,6)
    total = cube1 + cube2

    if cube1 == cube2:
        print("ДУБЛЬ")
    if total == 7 or total == 11:
        print(f"Выпало: {cube1} и {cube2}.Сумма: {total}")
        print("ДЖЕКПОТ!")
    else:
        print(f"Выпало:{cube1} и {cube2}. Сумма: {total}")
        print("ОБЫЧНЫЙ ХОД")
    answer = input(f"Бросать еще раз?(да/нет):")
    if answer != "да":
        print("Игра окончена! До встречи")
        break

   
