#===========================================Assignment=============================================================
#================================Digital Drive Asssignment Tic Tac Toe=============================================
print("Welcome to Tic Tac Toe Game")

a = ["1", "2", "3","4", "5", "6","7", "8", "9"]

def show():
    print(a[0], "|", a[1], "|", a[2])
    print("----------")
    print(a[3], "|", a[4], "|", a[5])
    print("----------")
    print(a[6], "|", a[7], "|", a[8])

player = "X"
for i in range(9):
    show()
    print("Player", player)
    pos = int(input("Enter position (1-9): "))
    if a[pos-1] == "X" or a[pos-1] == "O":
        print("Position already taken!")
        break

    a[pos-1] = player
    if (a[0] == a[1] == a[2] or
        a[3] == a[4] == a[5] or
        a[6] == a[7] == a[8] or
        a[0] == a[3] == a[6] or
        a[1] == a[4] == a[7] or
        a[2] == a[5] == a[8] or
        a[0] == a[4] == a[8] or
        a[2] == a[4] == a[6]):
        show()
        print("Player", player, "Wins!")
        break

    if player == "X":
        player = "O"
    else:
        player = "X"

else:
    show()
    print("Game Draw!")
