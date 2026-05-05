print ("weicome to our ATM,please enter your pin")
amount=5000 
pin=int(input("enter your pin:"))
if pin == 3456:
    print("pin accepted")
else:
    print ("invalid pin,please try again")
while True:
    if pin ==3456:
        print("welcome to your account")
        print("1. check balance")
        print("2. deposit money")
        print("3. withdraw money")
        print("4. exit")
        choice=int(input("enter your choice:"))
        if choice==1:
            def balance():
                balance=int(input("enter your pin:"))
                if balance==pin:
                    print("pin accepted")
                else:
                    print("invalid pin")
                print(f"your balance is {amount}Kshs")
            balance()
        elif choice==2:
            def deposit():
                deposit=int(input("enter amount to deposit"))
                print(f"you have deposited {deposit}Kshs")
            deposit()
        elif choice==3:
            def withdraw():
                withdraw=int(input("enter amount to withdraw:"))
                if withdraw <=amount:
                    print(f"you have withdrwan {withdraw}Kshs")
                else:
                    print("insufficient funds")
            withdraw()
        elif choice ==4:
                print("thank you for using our ATM")
