"""Home Run"""
def main():
    """Home Run"""
    num = int(input())
    homerun = float(input())
    ans = 0
    for _ in range(num):
        field = float(input())
        if homerun > field:
            ans += 1
    print(ans)
main()
