# Tic-Tac-Toe Game
# Two-player version
def display_board(board):
    print()
    print(" " + board[0] + " | " + board[1] + " | " + board[2])
    print("---+---+---")
    print(" " + board[3] + " | " + board[4] + " | " + board[5])
    print("---+---+---")
    print(" " + board[6] + " | " + board[7] + " | " + board[8])
    print()

def check_winner(board):
    # All possible winning combinations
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
    for combination in winning_combinations:
        a, b, c = combination

        if board[a] == board[b] == board[c]:
            if board[a] == "X" or board[a] == "O":
                return True

    return False

def play_game():
    player_x_score = 0
    player_o_score = 0
    board = ["1", "2", "3",
             "4", "5", "6",
             "7", "8", "9"]

    current_player = "X"
    game_over = False

    print("Welcome to Tic-Tac-Toe!")
    print("Player X and Player O will take turns.")
    print("Choose a number from 1 to 9 to place your mark.")

    while not game_over:
        print("Scoreboard:")
        print("Player X:", player_x_score)
        print("Player O:", player_o_score)
        display_board(board)

        print("Player", current_player + "'s turn")

        choice = input("Choose a space (1-9): ")

        # Check if the input is a valid number
        if not choice.isdigit() or int(choice) < 1 or int(choice) > 9:
            print("Invalid choice. Please enter a number from 1 to 9.")
            continue

        position = int(choice) - 1

        # Check if the selected space is available
        if board[position] == "X" or board[position] == "O":
            print("That space is already taken. Try again.")
            continue

        # Place the player's mark
        board[position] = current_player

        # Check for a winner
        if check_winner(board):
            display_board(board)
            print("Player", current_player, "wins!")
            game_over = True
                if check_winner(board):
            display_board(board)
            print("Player", current_player, "wins!")

            if current_player == "X":
                player_x_score += 1
            else:
                player_o_score += 1

            game_over = True

        # Check for a tie
        elif all(space == "X" or space == "O" for space in board):
            display_board(board)
            print("It's a tie!")
            game_over = True

        # Switch players
        else:
            if current_player == "X":
                current_player = "O"
            else:
                current_player = "X"
# Start the game
play_game()
