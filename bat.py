def print_board(board):
    """accepts a 2d list, loops through and prints it as a grid"""
    print('  ', end='') 
    for i in range(len(board)):
        #convert i to ascii - start at 65 for A
        char = chr(i+65)
        print(char, end=' ')
    print()
    for index, value in enumerate(board):
        print(index, end = ' ')
        for col in value:
            print(col, end= ' ')
        print()


def create_board(rows, cols):
    """Creates a 2D list with num of rows and cols<br>
    sets  all values to <strong>-</strong><br>
    throws exception for invalid values passed in"""
    board = []
    if (not isinstance(rows, int) or not isinstance(cols, int) or 
            rows < 1 or cols < 1):
        raise Exception("Invalid rows or cols passed in")
    for row in range(rows):
        board.append([])
        for col in range(cols):
            board[row].append("-")
    return board

def is_valid_shot(board, shot):
    return 0 <= shot[0] < len(board) and 0 <= shot[1] < len(board[shot[0]])
#board[shot[1]]shot[0]

def fire_shot(board, shot, comp_location =(0,0), user_location=(1,1)):
    if shot == comp_location:
        print('comp was hit')
        board[shot[0]][shot[1]] = 'c'
        game_over = True
    if shot == user_location:
        print('user was hit')
        board[shot[0]][shot[1]] = 'u'
        game_over = True
    else:
        board[shot[0]][shot[1]] = 'm'
    return game_over

def get_user_shot(board):
    """prompts the user for input, converts it to coords<br>
    validates the input is in range and returns a (row, col) tuple"""
    while True:
        coord_str = input('Please enter coordinates to fire on separated by a comma (eg. \'A,0\') : ')
        coords = coord_str.split(',')
        col = ord(coords[0].upper())-65
        shot = (int(coords[1]), col)
        if not is_valid_shot(board, shot):
            print('invalid shot taken')
            continue
        return shot
    
def main():
    board = create_board(8, 8)
    print_board(board)
    game_over = False
    while not game_over:
        shot = get_user_shot(board)
        print(shot)
        game_over = fire_shot(board,shot)


if __name__ == "__main__":
    main()


#goals:
"""
create a grid that looks like this:
  A B C D E F G H
0 - - - - - - - - 
1 - - - - - - - -
2 - - - - - - - -
3 - - - - - - - -
4 - - - - - - - -
5 - - - - - - - -
6 - - - - - - - -
7 - - - - - - - -

prompt the user for coordinates to place their ship

have the computer choose a random space to be it's ship (keep it hidden)

prompt the user for coordinates (eg. A1)

fire a shot on that coordinate

if the computer's ship is hit, report the win
otherwise, allow the computer to fire a shot at your ship
if your ship is hit, report the computer win
game over
"""