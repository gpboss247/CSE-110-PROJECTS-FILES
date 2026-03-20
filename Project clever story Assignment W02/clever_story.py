# This project clever story prompts the user for different words (adjective, animal, verbs, exclamation) and inserts them into a template to create a personalized story.
adjective = input("please enter an adjective:")
animal = input("please enter an animal:")
verb1 = input("pease enter a verb:")
exclamation = input("please enter an exclamation:")
verb2 = input("please enter a verb ")
verb3 = input("please enter a verb:")

exclamation = exclamation.capitalize()
print()
print(f"The other day, I was really in trouble. It all started when I saw a very {adjective} {animal} {verb1} down the hallway. \"{exclamation}!\" I yelled. But all I could think to do was to {verb2} over and over. Miraculously, that caused it to stop, but not before it tried to {verb3} right in front of my family.")