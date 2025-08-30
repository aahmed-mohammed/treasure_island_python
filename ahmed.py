import random

def play_game():
    print("welcome to treasure island")
    rounds = 0
    score = 0
    lives = 4
    inventory = []
    locations = ["cave", "jungle", "river"]

    while True:

        print(f"\n locations:{', '.join(locations)}")
        choice = input("where do you want to go? ")
        place = random.choice(locations)

        if choice == place:
            rounds += 1
            score += 5

            print(f"u safely explore the {choice}. (+5 points)")
    
            if random.randint(1, 4) == 1:
                item = random.choice(["key", "sword", "medicine", "life jacket"])
                inventory.append(item)
                print(f"u found a {item}! and added to ur inventory.")
        elif choice not in locations:
            print("invalid choice. please choose a valid location.")
            continue

        else:
            if choice == "cave":
                if "sword" in inventory:
                    print(f"u used ur sword to fight off the beast!")
                    inventory.remove("sword")
                else:
                    lives -= 1
                    print(f"u were attacked by a bear! u lost 1 life. ({lives} live(s) left)")

            elif choice == "jungle":
                if "medicine" in inventory:
                    print(f"u used the medicine to heal the venomous bite!")
                    inventory.remove("medicine")
                else:
                    lives -= 1
                    print(f"u were bitten by a snake! u lost 1 life. ({lives} live(s) left)")
            elif choice == "river":
                if "life jacket" in inventory:
                    print(f"u used ur life jacket to float safely down the river!")
                    inventory.remove("life jacket")
                else:
                    lives -= 1
                    print(f"u drowned in the river! u lost 1 life. ({lives} live(s) left)")

        print(f"lives: {lives} | score: {score} | inventory: {inventory}")

        if lives == 0:
            print(f"u died. ur final score is {score}")
            break
        if rounds == 5:
            if "key" in inventory:
                print(f"u have unlocked the treasure! ur final score is {score}")
            else:
                print("u need a key to unlock the treasure.")
                print(f"ur final score is {score}")

while True:
    play_game()
    again = input("do u want to play again? (yes/no): ").lower()
    if again != "yes":
        break