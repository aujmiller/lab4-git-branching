def intro():
    print("You wake up in a dark forest. You can go left, right, or center.")
    choice = input("Which direction do you choose? (left/right/center): ").strip().lower()
    if choice == "left":
        left_path()
    elif choice == "right":
        right_path()
    elif choice == "center":
        center_path()
    else:
        print("You stand still, unsure what to do. The forest swallows you.")

def left_path():
    print("You walk left and find a mysterious glowing sword stuck in a stone.")
    print("With your mighty strength, you pull the glowing sword out of the stone. Huzzah!")
    print ("SURPRISE! A goblin jumps out at you, wielding a rusty dagger! He attempts to slice you open, but your cat-like reflexes are no match. With one clean stroke, you behead the goblin.")

def right_path():
    print("You walk right and encounter a talking squirrel who challenges you to a duel.")

def center_path():
    print("You walk down the center path and nothing notable happens. Pick a side centrist.")

if __name__ == "__main__":
    intro()
