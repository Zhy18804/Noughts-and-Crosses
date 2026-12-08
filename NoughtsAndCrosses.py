#Noughts and crosses game
import os
import random

#utilities
def get_num(low, high):
    inpt = 0

    while True:
        inpt = input("")

        if not inpt.isdigit():
            print("Invalid Input")  
            continue

        inpt = int(inpt)

        if inpt >= low and inpt <= high:
            break
        else:
            print("Invalid Input")

    return inpt

def gen_grid(size):
    grid = []
    for i in range(0, size):
        grid.append([])
        for j in range(0, size):
            grid[i].append("[ ]")
    
    return grid

def grid_chec(grid):
    #returns nothing if no score yet, 0 if tie 1 or 2 if plyr 1 or 2 win
    scoreX = 0
    scoreO = 0

    #horizontal
    for i in range(len(grid)):
        scoreX = 0
        scoreO = 0

        for j in range(len(grid[i])):
            if grid[i][j] == "[X]":
                scoreX += 1
            elif grid[i][j] == "[O]":
                scoreO += 1
        
            if scoreX == len(grid):
                return 1
            elif scoreO == len(grid):
                return 2

    #vertical
    for i in range(len(grid)):
        scoreX = 0
        scoreO = 0

        for j in range(len(grid[i])):
            if grid[j][i] == "[X]":
                scoreX += 1
            elif grid[j][i] == "[O]":
                scoreO += 1
        
            if scoreX == len(grid):
                return 1
            elif scoreO == len(grid):
                return 2
    
    scoreX = 0
    scoreO = 0

    #left diagnonal
    for i in range(len(grid)):
        if grid[i][i] == "[X]":
            scoreX += 1
        elif grid[i][i] == "[O]":
            scoreO += 1

    if scoreX == len(grid):
        return 1
    elif scoreO == len(grid):
        return 2
    
    scoreX = 0
    scoreO = 0
    
    #right diagnonal
    for i in range(len(grid)):
        if grid[i][len(grid) - i - 1] == "[X]":
            scoreX += 1
        elif grid[i][len(grid) - i - 1] == "[O]":
            scoreO += 1

    if scoreX == len(grid):
        return 1
    elif scoreO == len(grid):
        return 2

    #tie
    for i in range(len(grid)):
        for j in range(len(grid[i])):
            if grid[i][j] == "[ ]":
                return -1

    return 0     

def print_gridf(grid):
    for i in range(0, len(grid)):
        row = ""
        for j in range(0, len(grid[i])):
            row += grid[i][j]
        
        print(row)

def tie():
    os.system("clear")
    print_gridf(grid)
    print(f"Its a tie!")
    input("Press enter to continue")

def win(plyr):
    os.system("clear")
    print_gridf(grid)
    print(f"Player {plyr} won!")
    input("Press enter to continue")

#displays
def main_menu():
    os.system("clear")
    print("Noughts and Crosses")
    print("1. Play")
    print("2. Exit")
    print("Enter your option:")
    
    return get_num(1, 2)

def get_gridsize():
    os.system("clear")
    print("Choose Grid Size")
    print("1. 3x3")
    print("2. 4x4")
    print("3. Custom")
    print("Enter your option:")

    opt = get_num(1, 3)

    if opt == 1:
        return 3
    elif opt == 2:
        return 4
    else:
        print("Set custom grid size:")
        custom = get_num(3, 10)
        return custom
    
def get_gamemode():
    os.system("clear")
    print("Choose Gamemode")
    print("1. 2 player")
    print("2. Against AI")

    return get_num(1, 2)

def get_plyr_move(gridsize, grid, plyr_num):
    print(f"Player {plyr_num}'s turn")

    while True: 
        print("Make your move")
        print("Row:")
        row = get_num(1, gridsize)
        print("Column:")
        col = get_num(1, gridsize)

        if grid[row - 1][col - 1] != "[ ]":
            print("Box is Occupied, try another one")
            continue
    
        grid[row - 1][col - 1] = "[X]" if plyr_num == 1 else "[O]"
        break

    return grid

def ai(grid, plyr_num):
    letter = "[X]" if plyr_num == 1 else "[O]"

    #check for winning moves      
    #block for opponent moves
    #take center if possible
    #take a corner if possible
    #take random spot

    empty_cells = []

    for i in range(0, len(grid)):
        for j in range(0, len(grid)):
            if grid[i][j] == "[ ]":
                empty_cells.append((i, j))

    if not empty_cells:
        return grid

    randomRow, randomCol = random.choice(empty_cells)

    grid[randomRow][randomCol] = letter

    return grid

#main gameloop
while True:
    opt = main_menu()

    if opt == 2:
        os.system("clear")
        break

    mode = get_gamemode()

    gridsize = get_gridsize()
    grid = gen_grid(gridsize)

    iteration = 0
    while True:
        os.system("clear")
        turn = 1 if iteration % 2 == 0 else 2

        if turn == 1:
            print_gridf(grid)
            grid = get_plyr_move(gridsize, grid, turn)
        elif turn == 2 and mode == 1:
            print_gridf(grid)
            grid = get_plyr_move(gridsize, grid, turn)
        else:
            print_gridf(grid)
            grid = ai(grid, 2)
            
        result = grid_chec(grid)
        if result == -1:
            iteration += 1
            continue
        elif result == 0:
            tie()
            break
        else: 
            win(turn)
            break