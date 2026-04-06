"""Sequence IV"""
def main():
    """Sequence IV"""
    num = int(input())
    start = 1
    for _ in range(num):
        for _ in range(1,num+1):
            print(start,end = " ")
            start +=1
        print()
main()
