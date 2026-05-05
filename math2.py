import math
print("welcome to this calculator made by crazy people")
print("choose an operation 1-5")
print("1.square root")
print("2. power")
print("3.area and circumfrence of a circle")
print("4. trigonometric functions")
print("5. rounding off")
choose=int(input("enter your choise operator:"))


if choose==1:
    num=float(input("enter your number:"))
    print("squareroot:",math.sqrt(num))
elif choose==2:
    base=float(input("enter a base:"))
    exp=float(input("enter an exponent:"))
    print("result:",math.pow(base, exp))
elif choose==3:
    radius=float(input("enter circle radius:"))
    print("1.calculate area")
    print("2.calculate circumference")
    choice=int(input("enter choice 1 or 2:"))
    if choice==1:
        area=math.pi*radius**2
        print("area of your circle is:", area)
    else:
        circumference=2*math.pi*radius
        print("circumference of your circle is:", circumference)
elif choose==4:
    angle=float(input("enter angle in degrees:"))
    angle=math.radians(angle)
    print("sin:", math.sin(angle))
    print("cos:", math.cos(angle))
    print("tan:", math.tan(angle))
elif choose==5:
    num=float(input("enter your number:"))
    print("rounded:", round(num))
    print("floor", math.floor(num))
    print("ceiling:", math.ceil(num))
else:
    print("invalid choise")