"""Milk"""
def main():
    """milk"""
    a = int(input())
    b = int(input())
    c = int(input())
    d = int(input())
    x = d//a
    ans = x
    countb = 0
    if b :
        y = x//b
        for _ in range(y):
            ans += c
            countb += c
    if countb >= b and b:
        for _ in range(countb//b):
            ans += c
            countb += c
    print(ans)
main()
