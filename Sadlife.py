"""Sad life"""
def main():
    """Sad life"""
    num = input().split()
    length = input()
    first = num.index(length)
    square = num.count(length)
    for _ in range(square):
        for _ in range(square):
            print(first,end = " ")
        print()
main()
