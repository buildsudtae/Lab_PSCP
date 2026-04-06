"""[Final 2020] ATM"""
def main():
    """[Final 2020] ATM"""
    start = int(input())
    while True:
        command = input()
        if command == "END":
            break
        if command[0] == "D":
            start += int(command[2:])
        elif command[0] == "W":
            start -= int(command[2:])
        if start <= 0:
            start = 0
    print(start)
main()
