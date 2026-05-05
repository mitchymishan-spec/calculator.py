import random

def roll_single():
    return random.randint(1, 6)

def roll_double():
    return random.randint(1, 6), random.randint(1, 6)

def play_game():
    print("🎲 Welcome to the Ludo Substitute Game! 🎲")

    # Get player names and ages
    name1 = input("Player 1, enter your name: ")
    age1 = int(input(f"{name1}, enter your age: "))
    name2 = input("Player 2, enter your name: ")
    age2 = int(input(f"{name2}, enter your age: "))

    # Age check
    if age1 < 16 or age2 < 16:
        print("Sorry, both players must be at least 16 years old to play.")
        return

    # Initialize scores
    score1 = 0
    score2 = 0

    # Game loop
    while True:
        for player, score in [(name1, score1), (name2, score2)]:
            mode = input(f"{player}, do you want to play 'single' or 'double' dice mode? ").lower()

            if mode == "single":
                input(f"{player}, press Enter to roll one dice...")
                dice = roll_single()
                print(f"{player} rolled a {dice}!")
                if player == name1:
                    score1 += dice
                else:
                    score2 += dice
                if dice == 6:
                    print(f"{player} gets another turn!")

            elif mode == "double":
                input(f"{player}, press Enter to roll two dice...")
                dice1, dice2 = roll_double()
                print(f"{player} rolled {dice1} and {dice2}!")
                if player == name1:
                    score1 += (dice1 + dice2)
                else:
                    score2 += (dice1 + dice2)
                if dice1 == 6 or dice2 == 6:
                    print(f"{player} gets another turn!")

            else:
                print("Invalid choice. Please type 'single' or 'double'.")
                continue

            print(f"🎯 Current Scores: {name1} = {score1}, {name2} = {score2}")

        # Ask if they want to continue
        choice = input("Do you both want to continue playing? (yes/no): ").lower()
        if choice != "yes":
            print("🏆 Final Scores:")
            print(f"{name1}: {score1}")
            print(f"{name2}: {score2}")
            if score1 > score2:
                print(f"🎉 {name1} wins!")
            elif score2 > score1:
                print(f"🎉 {name2} wins!")
            else:
                print("🤝 It’s a tie!")
            break

play_game()