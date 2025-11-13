# # You don't need to create the Room class yourself; it's already provided in the spookymanor library.
# # You just need to import it to use it in your game.
# from spookymanor.spookymanor import *

# # This block of code defines a room in the manor.
# front_porch = Room("Front Porch", "You are standing outside of the manor on the front porch. There's a lock on the door and you notice something under the welcome mat.\n")
# hallway = Room("Hallway", "The hallway is dark except for light shining in from underneath the bedroom door.")
# kitchen = Room("Kitchen", "The kitchen is full of dirty dishes and is really smelly. You hear something moving around near the oven.")
# garage = Room("Garage", "The garage is full of old junk. There's a car in here, but it's covered in a tarp, but it's been moved.")
# closet = Room("Closet", "The closet is stuffed full of files and boxes all the way to the ceiling. You can barely fit inside - or can you?")
# office = Room("Office", "The office is full of open books and has papers all over the floor. There's a computer on the desk, but it's password protected.")
# library = Room("Library", "The library is dark, dusty and very cold - you can see your breath. There are many bookshelves with only one book in the room.")
# bedroom = Room("Bedroom", "The bedroom is brightly lit and decorated with stuffed animals and posters for various boy bands.")

# # This block of code connects all of the rooms together. Take a look at the map in the instructions to see how they are connected.
# hallway.south = front_porch
# hallway.north = closet
# hallway.east = kitchen
# hallway.west = office
# kitchen.east = garage
# office.west = bedroom
# office.north = library

# # This block of code defines where keys are located and what room they unlock.
# front_porch.add_key_for(hallway)
# garage.add_key_for(office)
# hallway.add_key_for(closet)
# office.add_key_for(bedroom)

# # This block of code defines where the player's friends will be hiding.
# kitchen.add_friend("Kathleen")
# garage.add_friend("Collins")
# closet.add_friend("Hazel")

# # This line of code defines where a player will start in the game.
# set_current_room(front_porch)

# # This line of code provides the player with the story and kicks off the game.
# enter_the_manor()

# # This block of code is the main game loop. It will run forever until the player either wins or loses.
# while True:
#     print_slow(underline_text("What will you do now?\n"))
#     print_slow("You need to find " + str(remaining_friends()) + " more of your friends before you can escape!\n\n")
#     action = show_options("Look around for clues", "Move to another room", "Remind me where I am", "I give up. Get me out of here!")

#     if action == "Look around for clues":
#         get_current_room().look_around()
#         if get_current_room() == library:
#             print_slow(bold_text("What's that noise?!?\n"))
#             found_a_ghost()
#             print_slow("Oh no! You ran into the owners of the Manor - ghosts! You run out of the building as fast as you can. \n\nWhen you return back in the morning, you find that the manor has disappeared! \nIn it's place is a pile of rubble and a sign that says 'Coming Soon: Apartments!'\n\nBetter luck next time!")
#             quit()
#     elif action == "Move to another room":
#         get_current_room().show_move_options()
#     elif action == "Remind me where I am":
#         get_current_room().where_am_i()
#     elif action == "I give up. Get me out of here!":
#         found_a_ghost()
#         print_slow("Oh no! You ran home.\n\nWhen you return back in the morning, you find that the manor has disappeared! \nIn it's place is a pile of rubble and a sign that says 'Coming Soon: Apartments!'\n\nBetter luck next time!")
#         quit()

#     if get_current_room() == bedroom and remaining_friends() > 0:
#         print_slow("You see an open window on the bedroom wall.")
#         print_slow("Oh no! You can't escape without all of your friends!")

#     elif get_current_room() == bedroom and remaining_friends() == 0:
#         print_slow("You see an open window on the bedroom wall.")
#         print_slow("You and your friends climb out the window and escape. 🎉🎉 Congratulations - you escaped with your friends and won the game!! 🎉🎉")
#         quit()

#     if get_current_room() == front_porch:
#         print_slow(blue_text("It's starting to rain. "))
#         print_slow("Hurry back inside before you get SOAKED!\n\n")


# You don't need to create the Room class yourself; it's already provided in the spookymanor library.
# You just need to import it to use it in your game.
from spookymanor.spookymanor import *

# ================================
#        ROOM DEFINITIONS
# ================================
front_porch = Room(
    "Front Porch",
    "You are standing outside of the manor on the front porch. There's a lock on the door and you notice something under the welcome mat.\n"
)
hallway = Room("Hallway", "The hallway is dark except for light shining in from underneath the bedroom door.")
kitchen = Room("Kitchen", "The kitchen is full of dirty dishes and is really smelly. You hear something moving around near the oven.")
garage = Room("Garage", "The garage is full of old junk. There's a car in here, but it's covered in a tarp — and it looks like it’s been moved recently.")
closet = Room("Closet", "The closet is stuffed full of files and boxes all the way to the ceiling. You can barely fit inside — or can you?")
office = Room("Office", "The office is full of open books and has papers scattered all over the floor. There's a computer on the desk, but it's password protected.")
library = Room("Library", "The library is dark, dusty, and very cold — you can see your breath. There are many bookshelves but only one book on the table.")
bedroom = Room("Bedroom", "The bedroom is brightly lit and decorated with stuffed animals and posters for various boy bands.")

# ================================
#        ROOM CONNECTIONS
# ================================
hallway.south = front_porch
hallway.north = closet
hallway.east = kitchen
hallway.west = office
kitchen.east = garage
office.west = bedroom
office.north = library

# ================================
#        KEYS AND LOCKS
# ================================
front_porch.add_key_for(hallway)
garage.add_key_for(office)
hallway.add_key_for(closet)
office.add_key_for(bedroom)

# ================================
#        FRIEND LOCATIONS
# ================================
kitchen.add_friend("Kathleen")
garage.add_friend("Collins")
closet.add_friend("Hazel")

# ================================
#        START THE GAME
# ================================
set_current_room(front_porch)
enter_the_manor()

# ================================
#        MAIN GAME LOOP
# ================================
while True:
    print_slow(underline_text("What will you do now?\n"))
    print_slow(f"You need to find {remaining_friends()} more of your friends before you can escape!\n\n")

    action = show_options(
        "Look around for clues",
        "Move to another room",
        "Remind me where I am",
        "I give up. Get me out of here!"
    )

    # --- Look around action ---
    if action == "Look around for clues":
        get_current_room().look_around()

        # Special ghost encounter in the library
        if get_current_room() == library:
            print_slow(bold_text("What's that noise?!?\n"))
            found_a_ghost()
            print_slow(
                "Oh no! You ran into the owners of the Manor — ghosts! "
                "You run out of the building as fast as you can.\n\n"
                "When you return the next morning, you find that the manor has disappeared!\n"
                "In its place is a pile of rubble and a sign that says 'Coming Soon: Apartments!'\n\n"
                "Better luck next time!"
            )
            quit()

    # --- Move to another room ---
    elif action == "Move to another room":
        get_current_room().show_move_options()

    # --- Remind me where I am ---
    elif action == "Remind me where I am":
        get_current_room().where_am_i()

    # --- Quit the game ---
    elif action == "I give up. Get me out of here!":
        found_a_ghost()
        print_slow(
            "Oh no! You ran home.\n\n"
            "When you return back in the morning, you find that the manor has disappeared!\n"
            "In its place is a pile of rubble and a sign that says 'Coming Soon: Apartments!'\n\n"
            "Better luck next time!"
        )
        quit()

    # --- Bedroom escape logic ---
    if get_current_room() == bedroom:
        if remaining_friends() > 0:
            print_slow("You see an open window on the bedroom wall.")
            print_slow("Oh no! You can't escape without all of your friends!")
        else:
            print_slow("You see an open window on the bedroom wall.")
            print_slow(
                "You and your friends climb out the window and escape safely. 🎉🎉\n"
                "Congratulations — you escaped the haunted manor with all your friends!"
            )
            quit()

    # --- Optional front porch warning ---
    if get_current_room() == front_porch:
        print_slow(blue_text("It's starting to rain... "))
        print_slow("Hurry back inside before you get SOAKED!\n\n")
