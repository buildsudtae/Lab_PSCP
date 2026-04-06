"""Sequence VII"""
def main():
    """Sequence VII"""
    num = int(input())
    stop = 2
    for _ in range(num):
        for i in range(1,stop):
            print(i,end = " ")
        stop += 1
        print()
    for _ in range(num-1):
        for j in range(1,stop-2):
            print(j,end = " ")
        stop -= 1
        print()
main()
