# Final Project
# Dominic Dongell CS 31 - 72473 12/13/2026

import random
import csv

# save fighters to csv

filename = "fighters.csv"
def write_fighters(fighters):
    with open(filename, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerows(fighters)

# load fighters from csv

def read_fighters():
    fighters = []
    with open(filename, "r", newline="") as file:
        reader = csv.reader(file)
        for row in reader:
            row[2] = int(row[2])
            row[3] = int(row[3])
            row[4] = int(row[4])
            row[5] = int(row[5])
            row[6] = int(row[6])
            row[7] = int(row[7])
            row[8] = int(row[8])


            fighters.append(row)
    return fighters

# welcome message

def display_welcome():
    print()
    print("*" * 30)
    print("        FIGHT CLUB")
    print("*" * 30)

# main menu

def display_menu():
    print()
    print("*" * 30)
    print("Sucker Punch Menu")
    print("*" * 30)
    print("1 - Create a fighter")
    print("2 - List all fighters")
    print("3 - Search for a fighter")
    print("4 - Delete a fighter")
    print("5 - Fight")
    print("6 - Exit")
    print("-" * 30)
    print()
# generate fighter stats

def generate_fighter(name):

    # create a list and add fighter types

    fighters = ["Jujitsu Pro", "Judo Pro", "Karate Pro"]

    # generate random fighter from list go by index number to cycle through list and add if statements to assign the fighter type
    
    fighter_number = random.randint(0, 2)
    
    if fighter_number == 0:
        fighter_type = fighters[0]
    elif fighter_number == 1:
        fighter_type = fighters[1] 
    else:
        fighter_type = fighters[2]

    # use random.randit to generate random fighter stats
    
    hp = random.randint(50, 100)
    strength = random.randint(1, 10)
    speed = random.randint(1, 10)
    stamina = random.randint(1, 10)
    defense = random.randint(1, 10)
    wins = 0
    losses = 0


    # display output using f strings
    
    if name == "Opponent":
        print()
    else:
        print()
        print("*" * 20)
        print("Fighter Stats")
        print("*" * 20)
        print()
        print(f"Name: {name}")
        print(f"Type: {fighter_type}")
        print(f"Hp: {hp}")
        print(f"Strength: {strength}")
        print(f"Speed: {speed}")
        print(f"Stamina: {stamina}")
        print(f"Defense: {defense}")
        print(f"Wins: {wins}")
        print(f"Losses: {losses}")
        print()


    # store fighter stats

    fighter = [name, fighter_type, hp, strength, speed, stamina, defense, wins, losses]
    return fighter

# create and save new fighters

def create_fighter(fighters):
    print()
    print("*" * 30)
    print("Create a fighter.")
    print("*" * 30)
    print()
    name = input("Enter your fighter's name: ")
    while name == "":
        print("Please enter a valid name.")
        name = input("Enter your fighter's name: ")


    for fighter in fighters:
        if fighter[0].lower() == name.lower():
            print("A fighter with this name already exists.")
            return
        
    fighter = generate_fighter(name)
    fighters.append(fighter)
    write_fighters(fighters)
    print("Fighter successfully created!")

# Display all fighters

def list_fighters(fighters):
    print()
    print("*" * 30)
    print("Fighter List")
    print("*" * 30)
    print()
    for fighter in fighters:
        print(f"Name: {fighter[0]}")
        print(f"Type: {fighter[1]}")
        print(f"Hp: {fighter[2]}")
        print(f"Strength: {fighter[3]}")
        print(f"Speed: {fighter[4]}")
        print(f"Stamina: {fighter[5]}")
        print(f"Defense: {fighter[6]}")
        print()
        print("---------------- Fight Record -------------------")
        print(f"Wins: {fighter[7]}")
        print(f"Losses: {fighter[8]}")
        print("-" * 30)
        print()

    # search
def search_fighter(fighters):
    print()
    print("*" * 30)
    print("        Fighter Search")
    print("*" * 30)
    print()
    name = input("Enter the fighter's name: ")
    found = False
    for fighter in fighters:
        if fighter[0].lower() == name.lower():
            found = True
            print(f"Name: {fighter[0]}")
            print(f"Type: {fighter[1]}")
            print(f"Hp: {fighter[2]}")
            print(f"Strength: {fighter[3]}")
            print(f"Speed: {fighter[4]}")
            print(f"Stamina: {fighter[5]}")
            print(f"Defense: {fighter[6]}")
            print(f"Wins: {fighter[7]}")
            print(f"Losses: {fighter[8]}")
            print()
    if found == False:
        print("Fighter not found.")

def delete_fighter(fighters):
    print()
    print("*" * 30)
    print("        Delete fighter")
    print("*" * 30)
    print()
    name = input("Enter the fighter's name: ")
    found = False
    for fighter in fighters:
        if fighter[0].lower() == name.lower():
            found = True
            confirm = input("Are you sure?? (y/n): ").lower()
            while confirm != "y" and confirm != "n":
                print("Invalid selection.")
                confirm = input("Are you sure?? (y/n): ").lower()
            if confirm == "y":
                fighters.remove(fighter)
                write_fighters(fighters)
                print("Fighter successfully deleted.")
            else:
                print("Deletion canceled.")
            break 

    if found == False:
         print("Fighter not found.") 
            
# Select fighters for battle

def battle(fighters):
    if len(fighters) < 2:
        print("You need at least two fighters to fight.")
        return
    print()
    print("*" * 30)
    print("Fight Selection")
    print("*" * 30)
    print("1 - Manually select fighters")
    print("2 - Randomly select fighters")
    choice = input("Enter your selection: ")


    while choice != "1" and choice != "2":
        print("Invalid selection.")
        choice = input("Enter your selection: ")
    if choice == "2":
             player_number = random.randint(0, len(fighters) - 1)
             opponent_number = random.randint(0, len(fighters) - 1)
             
             while player_number == opponent_number:
                 opponent_number = random.randint(0, len(fighters) - 1)

             player = fighters[player_number]
             opponent = fighters[opponent_number]
    elif choice == "1":
        print()
        print("-" * 30)
        print()
        print("Available Fighters")
        for number, fighter in enumerate(fighters, start=1):
            print(f"{number} - {fighter[0]}")
        player_number = input("Select your fighter: ")
        while player_number.isdigit() == False or int(player_number) < 1 or int(player_number) > len(fighters):
            print("Invalid selection.")
            player_number = input("Select your fighter: ")

        player_number = int(player_number)
        opponent_number = input("Select your opponent: ")
        
        while opponent_number.isdigit() == False or int(opponent_number) < 1 or int(opponent_number) > len(fighters) or int(opponent_number) == player_number:
            print("Invalid selection.")
            opponent_number = input("Select your opponent: ")

        opponent_number = int(opponent_number)

        player = fighters[player_number - 1]
        opponent = fighters[opponent_number - 1]

    print()
    print("*" * 30)
    print("        Fight Matchup")
    print("-" * 30)
    
    print(f"{player[0]} VS {opponent[0]}")
    print()
    print("*" * 30)
    print("Fight Mode")
    print("*" * 30)
    print("1 - Manual Comabt")
    print("2 - Automatic Comabt")

    mode = input("Select your combat mode: ")
    while mode != "1" and mode != "2":
        print("Invalid selection.")
        mode = input("Select your combat mode: ")

    fight(player, opponent, mode)
    write_fighters(fighters)
    print("Fight results successfully saved.")
    

      
def main():
    display_welcome()
    fighters = read_fighters()

    while True:
        display_menu()
        choice = input("Enter your selection: ")
        if choice == "1":
            create_fighter(fighters)
        elif choice == "2":
            list_fighters(fighters)
        elif choice == "3":
            search_fighter(fighters)
        elif choice == "4":
            delete_fighter(fighters)
        elif choice == "5":
            battle(fighters)
        elif choice == "6":
            break
        else:
            print("Invalid selection. please try again.")
    print()
    print("*" * 30)
    print()
    print("Bye! Hope you didnt get hurt!")
    print("*" * 50)
    print("        Now leaving fight club.")
    print("*" * 50)
    print()
    print()

                

# fight function

def fight(player, opponent, mode):

    # store hp

    player_hp = player[2]
    opponent_hp = opponent[2]

    # add loop for fight rounds
    while player_hp > 0 and opponent_hp > 0:
        print()
        print("*" * 30)
        print("Fight")
        print("*" * 30)
        print()

     # display player stats

        print()
        print("-------------------- Fighter ----------------------")
        print()
    
        print(f"Fighter: {player[0]}")
        print(f"Type: {player[1]}")
        print()
        print(f"Hp: {player_hp}")
        print(f"Strength: {player[3]}")
        print(f"Speed: {player[4]}")
        print(f"Stamina: {player[5]}")
        print(f"Defense: {player[6]}")
        print()

    # display opponents stats

        print(f"Fighter: {opponent[0]}")
        print(f"Type: {opponent[1]}")
        print()
        print(f"Hp: {opponent_hp}")
        print(f"Strength: {opponent[3]}")
        print(f"Speed: {opponent[4]}")
        print(f"Stamina: {opponent[5]}")
        print(f"Defense: {opponent[6]}")
        print()
        print("*" * 20)

        # incorporating damage response
        if mode == "1":
            print()
            print("-" * 30)
            print("        Select Action")
            print("-" * 30)
            print()
            print("1 - Strike")
            print("2 - Heal")
            print("3 - Run")

            action = input("Select your action: ")

            while action != "1" and action != "2" and action != "3":
                print("Invalid selection.")
                action = input("Select your action: ")

        else:
            action = str(random.randint(1, 2))

        print()
        print("-" * 30)
        print("        Round Results")
        print("-" * 30)
        print()
        if action == "1":
            player_damage = random.randint(10, 25)
            player_damage = player_damage + player[3] - opponent[6]

            if player_damage < 1:
                player_damage = 1

            opponent_hp = opponent_hp - player_damage

            print(f"{player[0]} strikes for {player_damage} damage.")
        elif action == "2":
            healing = random.randint(5, 15) + player[5]
            player_hp = player_hp + healing

            if player_hp > player[2]:
                player_hp = player[2]

            print(f"{player[0]} healed. HP: {player_hp}")

        elif action == "3":
            print(f"{player[0]} ran away.")
            player_hp = 0
            break
        if opponent_hp > 0:
            opponent_action = random.randint(1, 2)

            if opponent_action == 1:
                opponent_damage = random.randint(10, 25)
                opponent_damage = opponent_damage + opponent[3] - player[6]

                if opponent_damage < 1:
                    opponent_damage = 1

                player_hp = player_hp - opponent_damage
                print(f"{opponent[0]} strikes for {opponent_damage} damage.")
            else:
                healing = random.randint(5, 15) + opponent[5]
                opponent_hp = opponent_hp + healing

                if opponent_hp > opponent[2]:
                    opponent_hp = opponent[2]

                print(f"{opponent[0]} healed. HP: {opponent_hp}")
            
       
        # display hp

        print()
        print("-" * 30)
        print("        Remaining Hp")
        print("-" * 30)
        print()
        print(f"Your Remaining HP: {player_hp}")
        print(f"Opponent Remaining HP: {opponent_hp}")

    # decide winner

    print()
    print("*" * 30)
    print("        Fight Complete")
    print("*" * 30)
    print()
    if player_hp == opponent_hp:
        print("Tie. Both fighters knocked out.")
    elif player_hp < opponent_hp:
        print("Opponent wins.")
        opponent[7] += 1
        player[8] += 1
        opponent[3] += 1
        print("Opponent strength increased by 1.")
    else:
        print(f"{player[0]} wins.")
        player[7] = player[7] + 1
        opponent[8] = opponent[8] + 1
        player[3] = player[3] + 1
        print("Player strength increased by 1.")
        print()
    

    




if __name__ == "__main__":
    main()