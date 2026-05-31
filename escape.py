## Locations:
    # Bedroom
    # Hallway
    # Bathroom
    # Kitchen

# House map
#            |----------|----------|
#            |          |          |
#            | Bedroom    Bathroom |
#            |          |          |
#  |---------|---    ---|----------|
#  |         |          |
#  | Kitchen   Hallway  |
#  |         |          |
#  |---------|----------|

START_LOCATION = "Bedroom"

def print_location(location: str) -> None:
    """
    Print the description of the current location.
    

    Args:
        location (str): The name of the location. Expected values are "Bedroom", "Bathroom", "Kitchen", or "Hallway".

    Returns:
        None

    Prints:
        A message indicating the current location if it is one of the expected values: "You are in the {location}."
        If the location is not recognized, it prints "Unknown location."
    """
    # Replace this comment with your implementation

    valid_locations = ["Bedroom","Bathroom", "Kitchen","Hallway"]
    if location in valid_locations:
        print(f"You are in the {location}.")
    else:
        print("Unknown location.")

def get_directions(location: str) -> str:
    """
    Return possible directions to move from the current location.

    Parameters:
    location (str): The current location of the player. Possible values are:
        - "Bedroom": Return: "d, s"
        - "Hallway": Return: "a, w"
        - "Bathroom": Return: "a"
        - "Kitchen": Return: "d"

    Returns:
    str: The directions available from the current location.
    """
    # Replace thos comment with your implementation
    if location == "Bedroom":
        return "d, s"
    elif location == "Hallway":
        return "a, w"
    elif location == "Bathroom":
        return "a"
    elif location == "Kitchen":
        return "d"
    return ""


def find_room_by_direction(location: str, direction: str) -> str:
    """
    Determine the new location based on the current location and direction.

    Parameters:
    location (str): The current location of the user. Possible values are 'Bedroom', 'Hallway', 'Bathroom', and 'Kitchen'.
    direction (str): The direction in which the user wants to move. Possible values are:
                     'd' for right,
                     's' for down,
                     'w' for up,
                     'a' for left.

    Returns:
    str: The new location after moving in the specified direction. 
         If the direction is invalid, print "Invalid direction. Try again." and return the current location.
    """
    # Replace this comment with your implementation
    if location == "Bedroom":
        if direction == "d":
            return "Bathroom"
        elif direction == "s":
            return "Hallway"
        
    elif location == "Hallway":
        if direction == "a":
            return "Kitchen"
        elif direction == "w":
            return "Bedroom"
        
    elif location == "Kitchen":
        if direction == "d":
            return "Hallway"
        
    elif location == "Bathroom":
        if direction == "a":
            return "Bedroom"
    
    print("Invalid direction. Try again.")
    return location


def game_loop(location: str) -> None:
    """
    Main game loop handling room navigation.
    Parameters:
        location (str): The starting location of the player.
    The function continuously prints the current location, retrieves the available directions,
    and prompts the player to choose a direction to move. The loop continues until the 
    player decides to exit by entering 'x'. The location is updated based on the player's 
    chosen direction.
    The function relies on the following helper functions:
    - print_location(location): Prints the current location.
    - get_directions(location): Retrieves the available directions from the current location.
    - find_room_by_direction(location, chosen_direction): Finds the next room based on the current location and chosen direction.
    When the player exits, a message "Exited the game." is printed.

    ** DO NOT CHANGE THIS FUNCTION **
    """
    while True:    
        print_location(location)
        available_directions = get_directions(location)
        print(f"You can go: {available_directions}")
        chosen_direction = input("Where do you want to go? ('x' to exit) ").lower()
        if chosen_direction  == 'x':
            break
        next_room = find_room_by_direction(location, chosen_direction)

        location = next_room
    
    print("Exited the game.")


def start_game() -> None:
    """
    Start the game.

    This function initializes the Escape Game by printing the game title to the console.
    It serves as the entry point for the game.
    """
    print("Escape Game")

if __name__ == "__main__":
    start_game()
    game_loop(START_LOCATION)
