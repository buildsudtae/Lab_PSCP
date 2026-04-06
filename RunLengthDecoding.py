"""Run Length Decoding"""
def main():
    """Run Length Decoding"""
    command = input()
    x = 0
    for i in command:
        if i.isnumeric():
            x += int(i)
        elif i.isalpha():
            for _ in range(x):
                print(i,end ="")
                x = 0
main()
