import random
import time

DEAD = 0
ALIVE = 1

def get_state_width(state):
    return len(state[0])

def get_state_height(state):
    return len(state)

def load_board_state(file_path):
    file_state = []
    with open(file_path, "r") as file:
        for line in file:
            tempList = []
            row_str = line.rstrip()
            for char in row_str:
                tempList.append(int(char))
            file_state.append(tempList)    
        
    return file_state 

def random_state(height, width):
    state_array = dead_state(height, width)
    
    for row in range(height):
        for col in range(width):
            num = round(random.uniform(0, 1),1)
            
            if num >= 0.5:
                cell_state = DEAD
            else:
                cell_state = ALIVE
            
            state_array[row][col] = cell_state
            
    return state_array

def dead_state(height, width):
    state_array = []
    for row in range(height):
        rowArr = []
        for col in range(width):
            rowArr.append(0)
        state_array.append(rowArr)
    return state_array

def next_cell_value(cell_pos, state):
    width = get_state_width(state)
    height = get_state_height(state)

    cell_row = cell_pos[0]
    cell_col = cell_pos[1]
    live_neighbors = 0
    
    for neighbor_row in range((cell_row-1), (cell_row+1)+1):
        if neighbor_row < 0 or neighbor_row >= height:
            continue
            
        for neighbor_col in range((cell_col-1), (cell_col+1)+1):
            
            if neighbor_col < 0 or neighbor_col >= width:
                continue
            
            if neighbor_col == cell_col and neighbor_row == cell_row:
                continue
            
            if state[neighbor_row][neighbor_col] == ALIVE:
                live_neighbors += 1
    
    if state[cell_row][cell_col] == ALIVE:
        if live_neighbors <= 1:
            return DEAD
        
        if live_neighbors <= 3:
            return ALIVE
        
        if live_neighbors > 3:
            return DEAD
    else:
        if live_neighbors == 3:
            return ALIVE
        else:
            return DEAD

def next_board_state(initial_state):
    height = get_state_height(initial_state)
    width = get_state_width(initial_state)
    next_state = dead_state(height, width)
    
    for row in range(height):
        for col in range(width):
            next_state[row][col] = next_cell_value((row,col), initial_state)
    
    return next_state

def render(board_state):
    #print("="*get_state_width(board_state))
    for row in range(len(board_state)):
        for col in range(len(board_state[row])):
            if board_state[row][col] == DEAD:
                print(" ", end="")
            else:
                print("#", end="")
        print("")
    
    
def main():
    
    starting_state = load_board_state("./ggg.txt")
    #starting_state = random_state(50,50)
    
    while True:
        render(starting_state)
        starting_state = next_board_state(starting_state)
        time.sleep(0.1)
    
main()