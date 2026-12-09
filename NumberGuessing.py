import random
num = random.randint(1,100)

print("Guess the number from 1 to 100")
while True:
    guess = int(input("Enter guessed number: "))
    if guess==num:
        print("Contrats!!! YOU GUESSED Coorect NUMBER")
        break
    elif guess>num:
        print("Number you guessed is larger than Secrete number")

    elif guess<num:
        print("Number you guessed is smaller than Scerete number")
        