def mix_portion(ingredient1,ingredient2):
    if ingredient1=="flour" and ingredient2=="water":
        print("dough")
    elif ingredient1=="tomatoes" and ingredient2=="chesse":
        print("pizza")
    elif ingredient1=="eggs" and ingredient2=="bread":
        print("toast")
    elif ingredient1=="groundnuts" and ingredient2=="water":
        print("peanut")
    elif ingredient1=="milk" and ingredient2=="coffee":
        print("breakfast")
    else:
        print("try another menu")
mix_portion("flour","water")