maize=200
goat=700
beans=300
chicken=800
prices={"maize":maize,"goat":goat,"chicken":chicken,"beans":beans,}
print("welcome to the village market!")
budget=int(input("how much money do you have?"))
items_needed=int(input("how many items do you want to buy?"))
chosen_item=[]
selected_items=""
item_counts={"maize":0,"beans":0,"goat":0,"chicken":0}
for num in range(item_counts):
    print("chooose item",num+1,"(maize,beans,goat,chicken):")
    item=input().lower().strip
if item in prices:
    selected_items+=1
    item_counts[item]+=1
else:
        print("is not sold in this market.skipping.")
total=0
prices={}
for item in "choosen_item":
    total=total+prices[item]
print("total cost of ypour items is:",total)
if total>budget:
    print("sorry, you dont have enough money.")
    print("your budget is:",budget)
else:
    remaining=budget-total
    print("purchase successful")
    print("you spent",total)
    print("money left:",remaining)



