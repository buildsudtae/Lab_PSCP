"""Sequence V"""
import math
def main():
    """Sequence V"""
    num = int(input())
    for _ in range(math.ceil(num/7)):
        for _ in range(7):
            print(num,end = " ")
            num -= 1
            if not num:
                break
        print()
main()
