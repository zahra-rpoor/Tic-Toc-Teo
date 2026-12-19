import tkinter as tk
result_label = None
window = tk.Tk()

board = [" "] * 9
current_player = "X"
window.title("Tic Tac Toe")
window.geometry("500x600")
window.configure(bg="#E897EA")


title = tk.Label(window, 
                 text="TIC-TAC-TOE",
                 font=("Arial", 24),
                 bg="#1E1E2E",
                   fg="white")
title.pack(pady=20)




def make_move(position, button):
    global current_player


    if game_over:
        return


    if board[position] == " ":
        board[position] = current_player
        button.config(text=current_player)

        check_winner()

        if game_over:
            return
    if current_player == "X":
        current_player = "O"
    else:
        current_player = "X"

    result_label.config(text=f"{current_player}'s turn")



def start_game():
    global result_label
    broad_frame = tk.Frame(window, bg="#1E1E2E")
    broad_frame.pack(pady=20)

    result_label = tk.Label(
    window,
    text="X's turn",
    font=("Arial", 16, "bold"),
    bg="#E897EA",
    fg="#1E1E2E"
)
  
    result_label.pack(pady=10)

    for row in range(3):
        for col in range(3):
            button = tk.Button(
                broad_frame, 
                text=" ", 
                font=("Arial", 24), 
                width=5, 
                height=2, 
                bg="#3E3E4E", 
                fg="white",)
            
            button.grid(row=row, column=col, padx=5, pady=5)

            position = row * 3 + col

            button.config(
                command=lambda pos=position, btn=button: make_move(pos, btn)
            )

start_button = tk.Button(
    window,
    text="Start Game",
    command=start_game
)
start_button.pack()


winning_combinations = [
    [0, 1, 2],
    [3, 4, 5],
    [6, 7, 8],
    [0, 3, 6],
    [1, 4, 7],
    [2, 5, 8],
    [0, 4, 8],
    [2, 4, 6]
]


game_over = False

def check_winner():
    global game_over

    for combination in winning_combinations:
        if (board[combination[0]] == current_player and
            board[combination[1]] == current_player and
            board[combination[2]] == current_player):

             result_label.config(text=f"{current_player} wins!")
             game_over = True
             return

    if " " not in board:
        print("It's a tie!")
        game_over = True

window.mainloop()