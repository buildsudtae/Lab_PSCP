"""Meteorite"""
def main():
    """Meteorite"""
    a = float(input())
    b = int(input())
    c = float(input())
    b2 = b
    ans = 0
    while True:
        if a < c:
            print(ans)
            break
        if not ans:
            ans += 1
            a /= b
        else:
            ans += b2
            a /= b
            b2 *= b
main()
