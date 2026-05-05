def reflex_mood(mood):
    # mood=str(input("enter mood(sad,happy,scared,tired):"))
    if mood=="sad":
        print("everything will be fine")
    elif mood=="happy":
        print("you are glowing")
    elif mood=="scared":
        print("calm down😎")
    elif mood=="tired":
        print("return to recharge")
    else:
        print("invalid")
reflex_mood("scared")