import random
secret = random.randint(1,100)
attemts = 0
while True:
    guest_input = input("Введите число от 1 до 100:")
    guess = int(guest_input)
    if guess < 1 or guess > 100 :
     print("Число введеное > 1 или < 100")
     continue
    attemts +=1
    if guess < secret:
       print("Больше")
    elif guess > secret:
       print("Меньше")
    else:
       print(f"Ты угадал за число попыток {attemts}")
       break
