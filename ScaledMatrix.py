"""ScaledMatrix"""
def main():
    """ScaledMatrix"""
    m = int(input())
    n  = int(input())
    mynum = []
    for _ in range(m*n):
        num = float(input())
        mynum.append(num)
    least = min(mynum)
    most = max(mynum)
    for _ in range(m):
        for _ in range(n):
            num = (mynum[0]-least)/(most-least)
            print(f"{num:.2f} ",end="")
            mynum.pop(0)
        print()
main()
