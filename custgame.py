# Import everything from the spooky manor library
from spookymanor.spookymanor import *

# ============================
#        ROOM CREATION
# ============================
entrance = Room("Tower Entrance", "You stand before an ancient stone tower. The heavy wooden door creaks as you push it open...")
hall = Room("Grand Hall", "The hall is lit by flickering candles. Portraits on the walls seem to watch your every move.")
study = Room("Study", "A room filled with dusty books and a typewriter that’s still clacking by itself!")
armory = Room("Armory", "Rusty swords, armor, and a faint metallic smell linger here. You sense someone — or something — nearby.")
balcony = Room("Balcony", "The moonlight shines through the mist. You can see the forest below, but the gate is locked tight.")
dungeon = Room("Dungeon", "Chains hang from the ceiling. A ghostly wail echoes in the distance...")
bedroom = Room("Master Bedroom", "The bed is perfectly made. The mirror in the corner shows someone behind you — but when you turn, no one’s there.")

# ============================
#        ROOM CONNECTIONS
# ============================
entrance.north = hall
hall.south = entrance
hall.east = study
hall.west = armory
study.north = balcony
armory.north = dungeon
dungeon.east = bedroom
bedroom.south = balcony

# ============================
#        KEYS & LOCKS
# ============================
entrance.add_key_for(hall)
study.add_key_for(balcony)
armory.add_key_for(dungeon)
dungeon.add_key_for(bedroom)

# ============================
#        FRIENDS HIDING
# ============================
study.add_friend("Luna")
armory.add_friend("Kai")
dungeon.add_friend("Mira")

# ============================
#        START GAME
# ============================
set_current_room(entrance)
enter_the_manor()

# ============================
#        MAIN GAME LOOP
# ============================
while True:
    print_slow(underline_text("What will you do now?\n"))
    print_slow("You still need to find " + str(remaining_friends()) + " of your friends before you can escape!\n\n")

    action = show_options(
        "Look around for clues",
        "Move to another room",
        "Remind me where I am",
        "I give up. Get me out of here!"
    )

    # ============================
    #        PLAYER ACTIONS
    # ============================
    if action == "Look around for clues":
        get_current_room().look_around()

        # Special ghost event in dungeon
        if get_current_room() == dungeon:
            print_slow(bold_text("You hear chains rattle... A GHOST appears! 👻"))
            found_a_ghost()
            print_slow("You run back to the entrance, heart pounding. The tower seems quieter now...\n")

        # Hidden event in the study
        elif get_current_room() == study:
            print_slow(blue_text("The typewriter stops and types: 'Find the key where the armor sleeps.'"))

    elif action == "Move to another room":
        get_current_room().show_move_options()

    elif action == "Remind me where I am":
        get_current_room().where_am_i()

    elif action == "I give up. Get me out of here!":
        found_a_ghost()
        print_slow("You sprint out of the tower into the forest.\nIn the morning, you find only ruins where the tower once stood.\n")
        quit()

    # ============================
    #        WIN / LOSE CHECKS
    # ============================
    if get_current_room() == bedroom and remaining_friends() > 0:
        print_slow("You see an open window in the bedroom.")
        print_slow("But you can’t escape without rescuing all of your friends!")

    elif get_current_room() == bedroom and remaining_friends() == 0:
        print_slow("You see an open window in the bedroom.")
        print_slow("You and your friends climb out together and escape into the forest. 🌕✨")
        print_slow(bold_text("🎉 Congratulations! You’ve escaped the Haunted Tower with everyone safe! 🎉"))
        quit()

    if get_current_room() == entrance:
        print_slow(blue_text("A cold breeze whispers: 'Do not look back...'"))
        print_slow("The tower looms behind you, daring you to return.\n\n")
