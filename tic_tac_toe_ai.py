def print_board(board):
    print()
    print(board[0] + " | " + board[1] + " | " + board[2])
    print("--+---+--")
    print(board[3] + " | " + board[4] + " | " + board[5])
    print("--+---+--")
    print(board[6] + " | " + board[7] + " | " + board[8])
    print()


def check_winner(board, player):
    win_positions = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]

    for position in win_positions:
        if all(board[i] == player for i in position):
            return True

    return False


board = ["1","2","3","4","5","6","7","8","9"]
current_player = "X"

while True:
    print_board(board)

    move = int(input(f"Player {current_player}, enter position (1-9): ")) - 1

    if board[move] not in ["X", "O"]:
        board[move] = current_player
    else:
        print("Position already occupied!")
        continue

    if check_winner(board, current_player):
        print_board(board)
        print(f"Player {current_player} wins!")
        break

    if all(cell in ["X", "O"] for cell in board):
        print_board(board)
        print("Match Draw!")
        break

    current_player = "O" if current_player == "X" else "X"