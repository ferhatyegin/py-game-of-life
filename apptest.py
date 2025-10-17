from app import next_board_state

if __name__ == "__main__":
    # Test #1 
    # If every cell is dead, all cells should stay dead
    info_title = "Dead cells with no live neighbors stay dead."
    init_state = [
        [0,0,0],
        [0,0,0],
        [0,0,0]
    ]
    
    expected_state = [
        [0,0,0],
        [0,0,0],
        [0,0,0]
    ]
    
    actual_next_state = next_board_state(init_state)
    
    if expected_state == actual_next_state:
        print("Passed #1 - ",info_title)
    else:
        print("Failed #1 - {0}\nExpected: {1}\nActual: {2}".format(info_title, expected_state, actual_next_state))

    # Test #2
    # A dead cell with exactly 3 live neighbors should come to life
    info_title = "Dead cell with 3 neighbors comes to life."
    
    init_state = [
        [0,0,1],
        [0,1,1],
        [0,0,0]
    ]
    
    expected_state = [
        [0,1,1],
        [0,1,1],
        [0,0,0]
    ]
    
    actual_next_state = next_board_state(init_state)
    
    if expected_state == actual_next_state:
        print("Passed #2 - ",info_title)
    else:
        print("Failed #2 - {0}\nExpected: {1}\nActual: {2}".format(info_title, expected_state, actual_next_state))
        
    # Test #3
    # Live cell with 0 or 1 neighbors will die.
    info_title = "Any cell with 0 or 1 neighbors will die."
    
    init_state = [
        [0,0,0],
        [0,1,0],
        [0,0,1]
    ]
    
    expected_state = [
        [0,0,0],
        [0,0,0],
        [0,0,0]
    ]
    
    actual_next_state = next_board_state(init_state)
    
    if expected_state == actual_next_state:
        print("Passed #3 - ",info_title)
    else:
        print("Failed #3 - {0}\nExpected: {1}\nActual: {2}".format(info_title, expected_state, actual_next_state))
    
    # Test #4 
    # Any live cell with 2 or 3 neighbors will stay alive.
    info_title = "Any live cell with 2 or 3 neighbors will stay alive."
    
    init_state = [
        [1,0,0],
        [1,1,0],
        [0,0,1]
    ]
    
    expected_state = [
        [1,1,0],
        [1,1,0],
        [0,1,0]
    ]
    
    actual_next_state = next_board_state(init_state)
    
    if expected_state == actual_next_state:
        print("Passed #4 - ",info_title)
    else:
        print("Failed #4 - {0}\nExpected: {1}\nActual: {2}".format(info_title, expected_state, actual_next_state))
    
    # Test #5
    # Any live cell with more than 3 live neighbor dies.
    
    info_title = "Any live cell with more than 3 live neighbor dies."
    
    init_state = [
        [1,1,0],
        [1,1,0],
        [0,1,0]
    ]
    expected_state = [
        [1,1,0],
        [0,0,1],
        [1,1,0]
    ]
    
    actual_next_state = next_board_state(init_state)
    
    if expected_state == actual_next_state:
        print("Passed #5 - ",info_title)
    else:
        print("Failed #5 - {0}\nExpected: {1}\nActual: {2}".format(info_title, expected_state, actual_next_state))