board = [" ", " ", " ",
         " ", " ", " ",
         " ", " ", " "]

current_player = "X"
while True:
    position = int(input(f"{current_player} player, choose a position from 1-9: "))
    if position < 1 or position > 9:
        print("Invalid position! Please choose a position from 1-9.")
        continue
    if board[position - 1] == " ":
        board[position - 1] = current_player
    else:
        print("This position is already occupied!")
        continue
   
    print(f"{board[0]} | {board[1]} | {board[2]}")


    print(f"{board[3]} | {board[4]} | {board[5]}")


    print(f"{board[6]} | {board[7]} | {board[8]}")

    if (board[0] == current_player and board[1] == current_player and board[2] == current_player or
    board[3] == current_player and board[4] == current_player and board[5] == current_player or
    board[6] == current_player and board[7] == current_player and board[8] == current_player or
    board[0] == current_player and board[3] == current_player and board[6] == current_player or
    board[1] == current_player and board[4] == current_player and board[7] == current_player or
    board[2] == current_player and board[5] == current_player and board[8] == current_player or
    board[0] == current_player and board[4] == current_player and board[8] == current_player or
    board[2] == current_player and board[4] == current_player and board[6] == current_player):

     print(f"{current_player} player wins!")
     break

    if " " not in board:
           print("It's a tie!")
           break

    if current_player == "X":
        current_player = "O"
    else:
        current_player = "X"

    
