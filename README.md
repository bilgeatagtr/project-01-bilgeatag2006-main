[![Review Assignment Due Date](https://classroom.github.com/assets/deadline-readme-button-22041afd0340ce965d47ae6ef1cefeee28c7c493a6346c4f15d667ab976d596c.svg)](https://classroom.github.com/a/c_plqRhg)
[![Open in Codespaces](https://classroom.github.com/assets/launch-codespace-2972f46106e565e64193e422d61a12cf1da4916b45550586e14ef0a7c637dd04.svg)](https://classroom.github.com/open-in-codespaces?assignment_repo_id=23115553)
# Text-based Escape Game
In this project, you will develop a text-based escape game using Python. The goal of an escape game is to navigate through different rooms, collect keys, and solve puzzles to ultimately escape. The game will be played entirely in the terminal, where players will input commands to move between rooms, interact with objects, and solve challenges.

Text-based adventure games have a long and rich history. One of the most famous and influential of these games is [Zork](https://en.wikipedia.org/wiki/Zork), released in 1980. Zork was one of the earliest interactive fiction games, where players explored an underground empire through text descriptions, solving puzzles and facing dangers.

The project is broken into four parts. In each part, you will develop a specific aspect of the game. Each part builds on the previous one, and in the final part you will customize the game as you wish.

# Part 1: Basic Room Navigation

In this part, you will create a basic navigation system where the player moves between four rooms in a house: the **Bedroom**, **Hallway**, **Bathroom**, and **Kitchen**. The house layout will be represented by an ASCII map. The player will use directional inputs to move between rooms by typing commands like `d` (right), `s` (down), `w` (up), or `a` (left), similar to movement in first-person games.

## Requirements and Goals
- Define four locations: **Bedroom**, **Hallway**, **Bathroom**, and **Kitchen**.
- Allow the player to move between the rooms by typing directions (`d`, `s`, `w`, `a`).
- Display the player's current location after every move, and provide them with the available directions.
- Implement `get_directions(location)` so it returns the directions string for the current room, and let `game_loop()` print `You can go: ...` using that returned value.

## House Map

This map shows the layout of the house and the location of each room. It serves as a reference to help you understand the room connections and should be used when guiding the player on available pathways. Keep in mind that the player must navigate through the `Hallway` and `Bedroom` to move from the `Kitchen` to the `Bathroom`, as there is no direct route between them.

> NOTICE: The ASCII layout is only a visual aid. Your implementation does not need to render an ASCII map.

```
            |----------|----------|
            |          |          |
            | Bedroom    Bathroom |
            |          |          |
  |---------|---    ---|----------|
  |         |          |
  | Kitchen   Hallway  |
  |         |          |
  |---------|----------|
```

## Example of Navigation

The navigation system mimics controls commonly found in first-person shooter (FPS) games and works like this:
- **`d`** (right) moves you to the next room on the right.
- **`s`** (down) moves you to the room below.
- **`w`** (up) moves you to the room above.
- **`a`** (left) moves you to the room on the left.

If you are in the **Bedroom**, you have two options:
- **Go to the Bathroom** by typing `d` (which corresponds to moving right).
- **Go to the Hallway** by typing `s` (which corresponds to moving down).

## Note

**Do NOT change function or variable names:** Keep the names of the provided functions exactly as they are. These names are used in the test file to validate your work. This is the same approach you practiced in your assignments. As always, **do NOT modify the test file**. This ensures that your code passes the tests as intended.

## Getting Started

- Open `escape.py` to start working on the project.

## How to Run
- Run the script directly in your terminal with `python escape.py` to see the output.

## Inputs
- Directions for movement:
  - `d` (right)
  - `s` (down)
  - `w` (up)
  - `a` (left)
- Exit the game:
  - `x` (ends the game)

## Expected Output
When you run your program, the console should display **exactly** the following text:

```
Escape Game
You are in the Bedroom.
You can go: d, s
Where do you want to go? ('x' to exit)
``` 
If the player types `d`, they move to the **Bathroom**, and the game should display:
``` 
You are in the Bathroom.
You can go: a
Where do you want to go? ('x' to exit)
```
If the player types `d` (which is an invalid direction), the game should display:
```
Invalid direction. Try again.
You are in the Bathroom.
You can go: a
Where do you want to go? ('x' to exit)
```
If the player types `k` (which is an invalid direction), the game should display:
```
Invalid direction. Try again.
You are in the Bathroom.
You can go: a
Where do you want to go? ('x' to exit)
```
If the player types `a`, they move back to the **Bedroom**, and the game should display:
``` 
You are in the Bedroom.
You can go: d, s
Where do you want to go? ('x' to exit)
``` 
If the player types `x`, the game exits, and the game should display:
``` 
Exited the game.
``` 

## Assignment Completion Procedures

You will complete and submit this assignment in a similar way to prior
assignments. To avoid cluttering up this README with the same instructions each
time, they have been broken out into a separate file. Please reference
[PROCEDURES.md](PROCEDURES.md) to see the details if you have forgotten.

In summary:

  1.  Complete the code for the assignment per the instructions
  2.  Run the script to test and debug
  3.  Execute the automated tests to ensure expected functionality

When finished, do not forget to:

  1.  Commit and Sync:
      - Switch to version control tab
      - Stage all changed files
      - _**Enter a commit message**_
      - Click Commit
      - Click Sync
  2. Validate your submission in GitHub
