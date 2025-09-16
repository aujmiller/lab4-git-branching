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

def right_path():
    print("You walk right and encounter a talking squirrel who challenges you to a duel.")
    print("The squirrel promises you power and riches beyond your wildest dreams if you can defeat his champion")
    print("A knight in full armor steps before you. After a long and grueling battle, your weapon slices the head of the knight off. As the helmet comes crashing down, the mask comes off. It's your own face. What does this mean Master Yoda??")

def center_path():
    print("You walk down the center path and nothing notable happens. Pick a side centrist.")

if __name__ == "__main__":
    intro()
