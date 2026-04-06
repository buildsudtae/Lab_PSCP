"""Sequence III"""
def main():
    """Sequence III"""
    num = int(input())
    start = 2
    for _ in range(num):
        for _ in range(num):
            print(start,end=" ")
            start += 1
        start -= num-1
        print()
main()
