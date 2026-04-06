"""Diamond I"""
def main():
    """Find the most vaule of the mine"""
    m = int(input())
    n = int(input())
    vaule = 0
    mostval = 0
    mine = []
    for _ in range(m):
        mine.append(list(map(int , input().split())))
    for i in range(n):
        for j in range(m):
            vaule += (mine[j][i])
        if vaule > mostval:
            mostval = vaule
        vaule = 0
    print(mostval)
main()
