# Our main goal is to make a game called **"Reach to the Treasure"**.
# Basically, this game is about choosing the right path.


input('''"Enter" to start the game!!''')

choice1 = input('''Type "right" to go right or type "left" to go left''')
if(choice1.lower() == "left"):
    choice2 = input('''Type "wait" to wait for the boat or type "swim" to go through swim''')
    if(choice2.lower() == "wait"):
        choice3 = input('''Type "yellow" to choose the yellow door, "red" to choose the red door, or "blue" to choose the blue door!''')
        if(choice3.lower() == "yellow"):
            print("You did it! You found the treasure!")
        else:
            print("Gameover")
    else:
        print("Gameover")
else:
    print("Gameover")