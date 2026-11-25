# Starting file for PROJECT 3
# 72473, Dominic Dongell, 11/24/2026


import random

def display_welcome():
    print("The Fighter Generator program")
    print()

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

    # display output using f strings
    
    if name == "Opponent":
        print()
    else:
        print()
        print("Fighter Stats")
        print()
        print(f"Name: {name}")
        print(f"Type: {fighter_type}")
        print(f"Hp: {hp}")
        print(f"Strength: {strength}")
        print(f"Speed: {speed}")
        print(f"Stamina: {stamina}")
        print(f"Defense: {defense}")
        print()

    # store fighter stats

    fighter = [name, fighter_type, hp, strength, speed, stamina, defense]
    return fighter

def main():
    display_welcome()
    choice = input("Would you like to generate a fighter? (y/n): ")
    while choice == "y":
            print()
            name = input("Enter your fighter's name: ")
            player = generate_fighter(name)
            fight_choice = input("Would you like to fight? (y/n): ")
            while fight_choice == "y":
                opponent = generate_fighter("Opponent")
                fight(player, opponent)
                fight_choice = input("Would you like to fight another round? (y/n): ")

            choice = input("Would you like to generate another fighter? (y/n): ")

    print()
    print("*" * 20)
    print()
    print("Bye! Hope you didnt get hurt!")
    print()

                

# fight function

def fight(player, opponent):

    # store hp

    player_hp = player[2]
    opponent_hp = opponent[2]

    # add loop for fight rounds
    while player_hp > 0 and opponent_hp > 0:
        print()
        print("*" * 30)
        print("Battle")
        print("*" * 30)
        print()

     # display player stats
    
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

        player_damage = random.randint(10, 25)
        opponent_damage = random.randint(10, 25)
        player_hp = player_hp - opponent_damage
        opponent_hp = opponent_hp - player_damage

        # display damage
        print()
        print(f"Fighter Damage: {player_damage}")
        print(f"Opponent Damage: {opponent_damage}")
        print()

        # display hp
        print(f"Your Remaining HP: {player_hp}")
        print(f"Opponent Remaining HP: {opponent_hp}")

    # decide winner

    if player_hp == opponent_hp:
        print("Tie. Both fighters knocked out.")
    elif player_hp < opponent_hp:
        print("Opponent wins.")
    else:
        print(f"{player[0]} wins.")
        print()

    




if __name__ == "__main__":
    main()