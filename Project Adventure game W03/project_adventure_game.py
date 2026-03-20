"""
Author = Onaimor Godspower
program = Project Adventure game - complete game 

"""

# i added the fairy section with the riddles to answer 
# i also added the perfect ending situation for the game 


#Welcome User to the Game and introduce them to the choices 

print("Welcome to camelot adventure game!!! ")

print()

print("You are walking through the dark camelot forest and find two items: a MATCH and a FLASHLIGHT.")
print("Which one do you want to pick up? ")

#Level 1: First choice
choice1 = input("Enter choice: ").lower()

if choice1 == "match":
    print("\n You pick up the match and strike it, camelot forest is illuminated. ")
    print("You see a Dragon, and then the match burns out")
    print("Do you want to RUN, or HIDE behind a tree?")

    #level2: Second choice - MATCH path
    choice2 = input("Enter choice: ").lower()    

    if choice2 == "run":
        print("\n You run as fast as you can through the dark camelot forest")
        print("While running fast you trip over a stone and fall into a small cave ")
        print("Inside the cave, you see a TORCH on the wall and a ROPE on the ground ")
        print("which of them do you take? ")

        #level3: Third choice - RUN path
        choice3 = input("Enter choice: ").lower()

        if choice3 == "torch":
            print("\n You grab the torch and light it with your matches")
            print("Your lighted torch reveals a tunnel out of the cave, you escape the dragon and out of camelot forest ")
            print("Congratulations you win! ")
        elif choice3 == "rope":
            print("\n You take the rope and try to climb out of the cave. ")
            print("You succesfully climbed out and got ") 
            print("But the Dragon was waiting for you ")  
            print("Game over! ")
        else:
            #Invalid choice for LEVEL 3 - RUN path
            print("\n That's not a valid choice ")
            print("The Dragon sets the cave on fire ")
            print("Game over! ")

    elif choice2 == "hide":
        print("\n You hide behind a tree holding your breath. ")
        print("The dragon walks around but can't find you and walks away. ")
        print("You see two paths ahead: one goes UP the mountain, one goes DOWN to a river ")
        print("which way do you go? ")

        #level 3: Third choice - HIDE path
        choice3 = input("Enter choice: ").lower()

        if choice3 == "up":
            print("\n You climb up the mountain and find some knights at the top!")
            print("You are saved! ")
            print("Congratulations you win! ")
        elif choice3 == "down":
            print("\n You go down to the river but the current is very strong ")
            print("And there are sharks in the river ")
            print("Game over! ")
        else:
            #Invalid choice for Level 3 - HIDE path
            print("\n That's not a valid choice ")
            print("You stand there confused and the Dragon catches up with you ")
            print("Game over! ")
    else:
        #Invalid choice for LEVEL 2 - MATCH path
        print("\n That's not a valid choice! ")
        print("You hesitate and the dragon hears you.")
        print("Game Over!")

elif choice1 == "flashlight":
    print("\n You pick up the flashlight and turn it on ")
    print("' You see a Pathway in camelot forest lit in front of you and also heard a noise from the side")
    print("Do you FOLLOW the path or LOOK in the trees for what made the noise? ")

    #level 2: Second choice - FLASHLIGHT path 
    choice2 = input("Enter choice: ").lower()

    if choice2 == "follow": 
        print("\n You follow the path and it leads to a crossroad ")
        print("A sign pointing LEFT to the village and RIGHT pointing to the mountain pass")
        print("which way do you go? ")

        #level 3: Third choice - FOLLOW path
        choice3 = input("Enter choice: ").lower()

        if choice3 == "left":
            print("\n You follow the sign to the camelot village and find friendly people who help you.")
            print("You made it out of the camelot forest safely!")
            print("Congratulations you win")
        elif choice3 == "right":
            print("\n You take the mountain pass but it's covered in snow and ice")
            print("You slip and fall off a cliff.")
            print("Game over! ")
        else:
            # Invalid choice for LEVEL 3 - FOLLOW path
            print("\n That's not a valid choice ")
            print("You get confused in the path and get lost ")
            print("Game over! ")

    elif choice2 == "look":
        print("\n You shine your flashlight into the trees ")
        print("You see a small fairy! It says, I can help you, but first you must answer my riddle.")
        print("The fairy asks: I have a HEART, a BRAIN, and a HOME, but I am not alive. What am I? ")

        #Level 3: Third choice - LOOK path (has 3 options instead of 2)
        choice3 = input("Enter choice: ").lower()

        if choice3 == "heart":
            print("\n The fairy shakes her head. That's not quite right. ")
            print("She disappears and you're left alone in the dark camelot forest.")
            print("Game over! ")
        elif choice3 == "brain":
            print("\n The fairy giggles. That's close but not the answer ")
            print("She gives you a hint and sends you on your way. ")
            print("You walk around a little and eventually find your way out. ")
            print("Congratulations you win! ")
        elif choice3 == "home":
            #secret perfect ending
            print("\n The fairy claps her hands! Correct! A tree has a heart (heartwood), a brain (the crown), and a home (for animals)! ")
            print("She gifts you a magical gift to defeat the Dragon that has been terrorizing the City of Camelot  ")
            print("And with the Dragon's Head in your hand, she put you in the path towards the Great city of Camelot to earn favour with the King! ")
            print("Congratulations! You win with the best ending! ")
        else:
            #Invalid choice for LEVEL 3 - LOOK path
            print("\n The fairy frowns. That's not even close!")
            print("She vanishes and leaves you alone in the dark. ")
            print("Game over! ")

    else:
        #Invalid choice for LEVEL 2 - FLASHLIGHT path
        print("\n That's not a valid choice ")
        print("you wander around until you flashlight batteries die ")
        print("Game over! ")

else:
    #Invalid choice for LEVEL 1
    print("\n That's not a valid choice! ")
    print("you are moving around aimelessly around camelot forest ")
    print("You can't decide and it get's darker")
    print("Game over! ") 

print()
print("Thanks for playing!")