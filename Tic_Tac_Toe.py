
import random

board = ["-", "-", "-", "-", "-", "-", "-", "-", "-"]

def display():
    print(board[0], "|", board[1], "|", board[2])
    print("--+---+--")
    print(board[3], "|", board[4], "|", board[5])
    print("--+---+--")
    print(board[6], "|", board[7], "|", board[8])

def winner():
    win = [
        [0,1,2], [3,4,5], [6,7,8],
        [0,3,6], [1,4,7], [2,5,8],
        [0,4,8], [2,4,6]
    ]

    for i in win:
        if board[i[0]] == board[i[1]] == board[i[2]] and board[i[0]] != "-":
            return True

    return False

print("WELCOME TO TIC TAC TOE")
print("1. Two Players")
print("2. Computer")

choice = input("Choose mode: ")

if choice == "1" or choice == "2":

    player = "X"

    for turn in range(9):
        display()

        if choice == "2" and player == "O":
            empty = []

            for i in range(9):
                if board[i] == "-":
                    empty.append(i)

            move = random.choice(empty)
            print("Computer chooses:", move + 1)

        else:
            move = input("Player " + player + ", enter position (1-9): ")

            if not move.isdigit():
                print("Enter a valid number!")
                continue

            move = int(move) - 1

            if move < 0 or move > 8:
                print("Invalid position!")
                continue

            if board[move] != "-":
                print("Position already taken!")
                continue

        board[move] = player

        if winner():
            display()
            print("Player", player, "wins!")
            break

        if "-" not in board:
            display()
            print("It's a Draw!")
            break

        if player == "X":
            player = "O"
        else:
            player = "X"

else:
    print("Invalid choice!")
