"""Diginity"""
def main():
    """Diginity"""
    ans = 0
    while True:
        num = input()
        if num == "0":
            break
        while True:
            for i in num:
                ans += int(i)
                num = str(ans)
            if ans < 10:
                print(ans)
                ans = 0
                break
            ans = 0
main()
