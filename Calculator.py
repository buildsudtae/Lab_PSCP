"""Calculator"""
def main():
    """Calculator"""
    num = int(input())
    ans = ""
    if num == 1:
        print(1)
    else:
        for i in range(1,num+1):
            ans += str(i)
            ans2 = len(ans) + num
        print(ans2)
main()
