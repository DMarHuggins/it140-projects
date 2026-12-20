"""Project Two: The Curse of the Pharaoh: After Dark."""

# D'Marius Huggins


def show_instructions():
    """Display the game objective and available commands."""
    print("The Curse of the Pharaoh: After Dark")
    print("Collect all six artifacts to defeat the Pharaoh's Guardian.")
    print("Move commands: go North, go South, go East, go West")
    print("To collect an item, type: get 'item name'")
    print("Type exit to quit the game.")
    print("Good luck!")


def show_status(current_room, inventory, rooms):
    """Display the player's current game status."""
    print("\n----------------------------")
    print("Current Room:", current_room)
    print("Inventory:", inventory)

    if rooms[current_room]["item"] is not None:
        print("You see:", rooms[current_room]["item"])
    else:
        print("There are no items in this room.")

    print("----------------------------")


def main():
    """Run the main gameplay loop."""

    rooms = {
        "Security Control Room": {
            "West": "Egyptian Exhibition Hall",
            "item": None
        },
        "Egyptian Exhibition Hall": {
            "East": "Security Control Room",
            "North": "Mummy Preservation Room",
            "item": "Ankh of Eternity"
        },
        "Mummy Preservation Room": {
            "South": "Egyptian Exhibition Hall",
            "North": "Holographic Pharaoh Gallery",
            "item": "Scarab of Rebirth"
        },
        "Holographic Pharaoh Gallery": {
            "South": "Mummy Preservation Room",
            "East": "Archaeology Laboratory",
            "item": "Crown of the Pharaoh"
        },
        "Archaeology Laboratory": {
            "West": "Holographic Pharaoh Gallery",
            "East": "Underground Artifact Vault",
            "item": "Book of the Nameless"
        },
        "Underground Artifact Vault": {
            "West": "Archaeology Laboratory",
            "South": "Digital Hieroglyphic Chamber",
            "item": "Heart of Osiris"
        },
        "Digital Hieroglyphic Chamber": {
            "North": "Underground Artifact Vault",
            "East": "Pharaoh's Chamber",
            "item": "Eye of the Void"
        },
        "Pharaoh's Chamber": {
            "West": "Digital Hieroglyphic Chamber",
            "item": None
        }
    }

    current_room = "Security Control Room"
    inventory = []

    show_instructions()

    while True:
        show_status(current_room, inventory, rooms)

        command = input("Enter your move: ").strip()

        if command.lower().startswith("go "):
            direction = command[3:].capitalize()

            if direction in rooms[current_room]:
                current_room = rooms[current_room][direction]

                if current_room == "Pharaoh's Chamber":
                    if len(inventory) == 6:
                        print("You collected all six artifacts!")
                        print("You defeated the Pharaoh's Guardian!")
                        print("Congratulations! You win!")
                    else:
                        print("The Pharaoh's Guardian has found you!")
                        print("You did not collect all six artifacts.")
                        print("GAME OVER!")
                    break
            else:
                print("You cannot go that way!")

        elif command.lower().startswith("get "):
            requested_item = command[4:].strip().strip("'\"")
            room_item = rooms[current_room]["item"]

            if room_item is not None:
                if requested_item.lower() == room_item.lower():
                    inventory.append(room_item)
                    print("You collected:", room_item)
                    rooms[current_room]["item"] = None
                else:
                    print("That item is not in this room.")
            else:
                print("There is no item to collect here.")

        elif command.lower() == "exit":
            print("Thanks for playing!")
            break

        else:
            print("Invalid command. Try again.")


if __name__ == "__main__":
    main()