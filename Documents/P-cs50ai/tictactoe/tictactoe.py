"""
Tic Tac Toe Player
"""

import math


X = "X"
O = "O"
EMPTY = None


def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]


def player(board):
    """
    Returns player who has the next turn on a board.
    """
    x,y=0,0
    for i in range(len(board)):
       for j in range(len(board[i])):
            if board[i][j] == "X":
                x+=1
            elif board[i][j] == "O":
                y+=1
    return "X" if x==y else "O"


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """

    
    actions = set()
    if terminal(board):
            return actions
    for i in range(3):
        for j in range(3):
            if board[i][j] == EMPTY:
                actions.add((i, j))
    return actions



def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    if action not in actions(board):
            raise ValueError
    i,j=action
    curr_player = player(board)
    new_board = [row.copy() for row in board] #copy old board, row for row
    if curr_player=="X":
        new_board[i][j] = "X"
    else:
        new_board[i][j] = "O"
    return new_board
    
    


#how to efficiently check all cases :(
#not finished

def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    for i in range(len(board)):
        if board[i][0] == board[i][1] == board[i][2]: #horizontal check: ——
            if board[i][0] is not EMPTY:
                return board[i][0]
        
    for i in range(len(board[0])): #vertical check: |
        if board[0][i]==board[1][i]==board[2][i]:
            if board[0][i] is not EMPTY:
                        return board[0][i]
            
    if board[1][1]==board[0][0]==board[2][2]: #one diagonal check: \
        if board[1][1] is not EMPTY:
                                return board[1][1]

    if board[2][0]==board[1][1]==board[0][2]: #another diagonal check: /
        if board[1][1] is not EMPTY:
            return board[1][1]

    return False


def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    if winner(board): #if exists winner
        return True
    for i in range(len(board)):
        for j in range(len(board[i])):
            if not board[i][j]: #if it's not empty
                return False
    return True


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    
    if winner(board) == "X":
        return 1
    elif winner(board) == "O":
        return -1
    else:
        return 0

def max_value(board):
    if terminal(board):
        return utility(board) #who won

    v = -math.inf #could just be -2

    for action in actions(board):
        v = max(v, min_value(result(board, action))) #best possible result if the opponent plays the best they can

    return v


def min_value(board):
    if terminal(board):
        return utility(board)

    v = math.inf #could be 2

    for action in actions(board):
        v = min(v, max_value(result(board, action))) #best possible result if the opponent plays the best they can


    return v


def minimax(board):
    if terminal(board):
        return None

    best_action = None

    if player(board) == X:
        best_value = -math.inf

        for action in actions(board):
            value = min_value(result(board, action))

            if value > best_value:
                best_value = value
                best_action = action

    else:
        best_value = math.inf

        for action in actions(board):
            value = max_value(result(board, action))

            if value < best_value:
                best_value = value
                best_action = action

    return best_action
