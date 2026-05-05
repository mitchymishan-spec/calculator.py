health=str(input("what is your healthy status?healthy(a), injured(b), critical(c):"))
energy=str(input("whats your energy level?rested(a), tired(b), exhausted(c):"))
item=str(input("what inventory do you have?torch(a),map(b),rope(b),food(c),weapon(c):"))
daytime=str(input("morning(a), afternoon(b),night(c):"))
if health and energy and item=="a":
    print("you can proceed")
elif health and energy and item=="b":
    print("permission granted,we are good to go but consider your health")
elif health and energy and item=="C":
    print("donr be discouraged,you gat this!")
else:
    print("nothing is impossible")