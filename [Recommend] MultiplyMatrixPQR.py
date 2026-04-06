"""[Recommend] MultiplyMatrixPQR"""
def main():
    """[Recommend] MultiplyMatrixPQR"""
    p = int(input())
    q = int(input())
    r = int(input())
    first = []
    for i in range(p):
        first.append([int(input()) for _ in range(q)])
    second = []
    for i in range(q):
        second.append([int(input()) for _ in range(r)])
    mynum = [[0 for _ in range(r)] for _ in range(p)]
    for i in range(p):
        for j in range(r):
            for k in range(q):
                mynum[i][j] += first[i][k] * second[k][j]
    for i in mynum:
        for j in i:
            print(j,end = " ")
        print()
main()
