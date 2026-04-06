"""[Recommend] TicTacToe"""
def main():
    """[Recommend] TicTacToe"""
    result = [input() for _ in range(3)]
    for i in result:
        if i == "OOO":
            print("O WIN")
            return
        if i == "XXX":
            print("X WIN")
            return
    for i in range(3):
        if result[0][i] == result[1][i] == result[2][i] == "O":
            print("O WIN")
            return
        if result[0][i] == result[1][i] == result[2][i] == "X":
            print("X WIN")
            return
    if result[0][0] == result[1][1] == result[2][2] == "O" \
    or result[0][2] == result[1][1] == result[2][0] == "O":
        print("O WIN")
    elif result[0][0] == result[1][1] == result[2][2] == "X" \
    or result[0][2] == result[1][1] == result[2][0] == "X":
        print("X WIN")
    else:
        print("DRAW")
main()
