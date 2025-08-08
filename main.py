#!/usr/bin/env python
import os

def show_maze(maze: list[list[str]]) -> None:
    for row in maze:
        for col in row:
            print(col, end="")
        print("")

# Player maze map
# '#' Impassable wall
# ' ' Passable floor
# 'S' Start position
# 'E' End position
maze: list[list[str]] = [
    ["#", "#", "#", "#", "#", "#"],
    ["#", " ", " ", "#", "#", "#"],
    ["#", "#", " ", "#", " ", "#"],
    ["#", " ", " ", " ", " ", "#"],
    ["#", " ", "#", "#", " ", "#"],
    ["#", "S", "#", "#", "E", "#"],
    ["#", "#", "#", "#", "#", "#"],
]

# Player start position
player_row: int = -1
player_col: int = -1

# Determine the player start position based on maze data
for row_index, row in enumerate(maze):
    for col_index, col in enumerate(row):
        if col == "S":
            player_row = row_index
            player_col = col_index
            break

#print(f"Player starts at R{player_row} C{player_col}")
while True:
    # Clear screen
    if os.name == "nt":
        os.system("cls")
    else:
        os.system("clear")

    show_maze(maze)

    # Show basic menu
    print("0) Give Up")
    print("1) Move N")
    print("2) Move E")
    print("3) Move S")
    print("4) Move W")
    choice: str = input("What direction do you want to move? ")

    # Process command
    if choice == "0":
        # Exit early
        print("You gave up, the darkness won.")
        break
    elif choice == "1":
        # Move North
        if maze[player_row-1][player_col] == " ":
            maze[player_row][player_col] = " "
            player_row -= 1
            maze[player_row][player_col] = "S"
        elif maze[player_row-1][player_col] == "#":
            print("Cannot move north, there is a wall there...")
        elif maze[player_row-1][player_col] == "E":
            maze[player_row][player_col] = " "
            player_row -= 1
            maze[player_row][player_col] = "S"
            print("You found the exit!")
            break
    elif choice == "2":
        # Move East
        if maze[player_row][player_col+1] == " ":
            maze[player_row][player_col] = " "
            player_col += 1
            maze[player_row][player_col] = "S"
        elif maze[player_row][player_col+1] == "#":
            print("Cannot move east, there is a wall there...")
        elif maze[player_row][player_col+1] == "E":
            maze[player_row][player_col] = " "
            player_col += 1
            maze[player_row][player_col] = "S"
            print("You found the exit!")
            break
    elif choice == "3":
        # Move South
        if maze[player_row+1][player_col] == " ":
            maze[player_row][player_col] = " "
            player_row += 1
            maze[player_row][player_col] = "S"
        elif maze[player_row+1][player_col] == "#":
            print("Cannot move south, there is a wall there...")
        elif maze[player_row+1][player_col] == "E":
            maze[player_row][player_col] = " "
            player_row += 1
            maze[player_row][player_col] = "S"
            print("You found the exit!")
            break
    elif choice == "4":
        # Move West
        if maze[player_row][player_col-1] == " ":
            maze[player_row][player_col] = " "
            player_col -= 1
            maze[player_row][player_col] = "S"
        elif maze[player_row][player_col-1] == "#":
            print("Cannot move west, there is a wall there...")
        elif maze[player_row][player_col-1] == "E":
            maze[player_row][player_col] = " "
            player_col -= 1
            maze[player_row][player_col] = "S"
            print("You found the exit!")
            break
    else:
        print(f"{choice} is an unknown option, you didn't do anything this round")

    # Wait for the user to press enter to show menu again
    input("Press <enter> to continue")
