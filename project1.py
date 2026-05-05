time=str(input("what time of the day did you take coffee?morning(a), afternoon(b), evening(c):")).strip().lower()
weather=str(input("how was the weather?hot(a), cold(b), rainy(c):"))
drink=str(input("what type was your choice?milky(a), creamy(b),plain(c):"))
cups=str(input("size of your cup?small(a), medium(b), large(c):"))
if time and weather and drink =="a":
        print("you picked the best choice and the cost of your drinks is 90ksh")
elif time and weather and drink =="b":
        print("the best combi made and the cost of your drinks is 70ksh")
elif time and weather and drink=="c":
        print("perfect choice pal and the cost of your drinks is 60ksh")
else:
        print("not bad.everything for you and cost of your drinks is 80ksh")




