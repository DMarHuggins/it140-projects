"""Module Six Milestone starter for the simplified movement prototype."""

# A dictionary for the simplified dragon text game.
# The dictionary links a room to other rooms.
rooms = {
    "Great Hall": {"south": "Bedroom"},
    "Bedroom": {"north": "Great Hall", "east": "Cellar"},
    "Cellar": {"west": "Bedroom"},
}


# TODO: Set the player's starting room for the simplified prototype.
current_room = 'Great Hall'

# TODO: Create the gameplay loop required by the milestone.
while current_room != 'exit': 

    # Display the player's current room.
    print(f"\nYou are currently in the {current_room}.")

    # Ask the player for a direction to move.
    command = input("Enter a direction (north, south, east, west) or 'exit' to quit: ").lower().strip()
# TODO: Run and debug all milestone cases in prototype/README.md.

