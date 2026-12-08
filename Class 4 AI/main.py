#tic tac toe
import random 
def show_board(board):
    print()
    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")
    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")
    print(board[6], "|", board[7], "|", board[8])
    print()
def player_move(board):
    while True:
        move = input("choose a spot between 1-9")
        if move.isdigit():
            move = int(move)-1
            if 0 <= move <= 8 and board[move] not in ['X','0']:
                board[move] = 'X'
                break
        print("invalid move try again")
def check_winner(board,symbol):
    wins = [[0,1,2], [3,4,5], [6,7,8], [0,3,6], [1,4,7], [2,5,8], [0,4,8], [2,4,6]]
    for combo in wins:
        if board[combo[0]] == board[combo[1]] == board[combo[2]] == symbol:
            return True
    return False
def is_full(board):
    return all(space in ['X', 'O'] for space in board)
def computer_move(board):
    empty_spots = [i for i in range(9) if board[i] not in ['X', 'O']]
    move = random.choice(empty_spots)
    board[move] = '0'

def play_game():
    print("welcome to tic tac toe")
    board = [str(i+1) for i in range(9)]
    while True:
        show_board(board)
        player_move(board)
        if check_winner(board,'X'):
            show_board(board)
            print("you won")
            break
        if is_full(board):
            show_board(board)
            print("it's a tie")
            break
        computer_move(board)
        if check_winner(board,'0'):
            show_board(board)
            print("computer won")
            break
        if is_full(board):
            show_board(board)
            print("tie")
            break
play_game()