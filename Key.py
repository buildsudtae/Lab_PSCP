"""Key"""
def main():
    """Key"""
    num = input()
    sumnum = 0
    for i in num:
        sumnum += int(i)
    lastthreenum = int(num[10:]) * 10
    ans = lastthreenum + sumnum
    if len(str(ans))>4:
        ans = str(ans)[::-1]
        ans = str(ans)[:4]
        ans = str(ans)[::-1]
        print(ans)
    elif ans < 1000:
        print(ans+1000)
    else:
        print(ans)
main()
