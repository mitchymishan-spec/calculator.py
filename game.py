import random
def mind_reader(target,guess):
    if guess <target:
        return"higher"
    elif guess>target:
        return"lower"
    else:
        return"correct"

target=(7)
while True:
    guess=int(input("enter your guess:"))
    result=mind_reader(target,guess)
    print(result)

# import random
# def mind_reader(target,guess):
#     if guess<target:
#         print("higher")
#     elif guess>target:
#         print("lower")
#     else:
#         print("correct")
# while True:
#     guess=input("enter a number")
#     target=random.choice(options)
#     options=
