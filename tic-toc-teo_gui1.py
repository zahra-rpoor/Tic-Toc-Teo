import tkinter as tk
result_label = None
window = tk.Tk()

board = [" "] * 9
current_player = "X"
window.title("Tic Tac Toe")
window.geometry("500x650")
window.configure(bg="#F7E8ED")


title = tk.Label(window, 
                 text="TIC-TAC-TOE",
                 font=("Georgia", 26),
                 bg="#FFF9F5",
                 fg="#65465D"
                   )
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
    broad_frame = tk.Frame(window,  bg="#FFF9F5")
    broad_frame.pack(pady=20)

    result_label = tk.Label(
    window,
    text="X's turn",
    font=("Segoe UI", 13),
   bg="#FFF9F5",

   fg="#A77B91"
)
  
    result_label.pack(pady=10)

    for row in range(3):
        for col in range(3):
            button = tk.Button(
                broad_frame, 
                text=" ", 
                font=("Segoe UI", 28, "bold"), 
                width=5, 
                height=2, 
                bg="#F7E8ED",
                fg="#D0809C",
                activebackground="#FADDE7",
               activeforeground="#D0809C",
               relief="flat",)
            
            button.grid(row=row, column=col, padx=5, pady=5)

            position = row * 3 + col

            button.config(
                command=lambda pos=position, btn=button: make_move(pos, btn)
            )

start_button = tk.Button(
    window,
    text="New Game",
    command=start_game,
     font=("Segoe UI", 12, "bold"),
    bg="#D99AAA",
    fg="white",
    activebackground="#C9879A",
    activeforeground="white",
    relief="flat",
    padx=25,
    pady=10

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


#     global game_over

#     for combination in winning_combinations:
#         if (board[combination[0]] == current_player and
#             board[combination[1]] == current_player and
#             board[combination[2]] == current_player):

#             result_label.config(
#                text=f"{current_player} WINS! ",
#                fg="#C44575",
#                font=("Georgia", 24, "bold"),
#            )
#         game_over = True
#         return

# if " " not in board:
#       result_label.config(
#             text="IT'S A TIE! ♡",
#             font=("Georgia", 24, "bold"),
#             fg="#A77B91"
#         )
def check_winner():
    global game_over

    for combination in winning_combinations:
        if (board[combination[0]] == current_player and
            board[combination[1]] == current_player and
            board[combination[2]] == current_player):

            result_label.config(
                text=f"{current_player} WINS! ",
                fg="#C44575",
                font=("Georgia", 24, "bold")
            )

            game_over = True
            return

    if " " not in board:
        result_label.config(
            text="IT'S A TIE! ♡",
            font=("Georgia", 24, "bold"),
            fg="#A77B91"
        )

        game_over = True
        



window.mainloop()