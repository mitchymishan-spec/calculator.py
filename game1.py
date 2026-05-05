import random
number=random.randint(1 ,50)
attempt = 0
while True:
        guess = int(input("guess the number(1-50):"))
        attempt+=1
        if guess < number:
            print("Too low")
        elif guess > number:
            print("Too high")
        else:
            print(f"you guessed in {attempt} attempt")      


