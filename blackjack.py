"""."""
def main():
    """."""
    many = int(input())
    total = 0
    a = 0
    for _ in range(many):
        get = input().strip()
        if get.isnumeric():
            total += int(get)
        elif get in ("J", "Q", "K"):
            total += 10
        elif get == "A":
            a += 1
    if a == 1:
        if total + 11 <= 21:
            total += 11
        else:
            total += 1
    elif a > 1 :
        for _ in range(a):
            if total + 11 < 21:
                total += 11
            else:
                total += 1
    print(total)
main()
