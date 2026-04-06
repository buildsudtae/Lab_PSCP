"""Pringles"""
def main():
    """Pringles"""
    top = input()
    mid = input()
    under = input()
    num = int(input())
    count = 1
    ans = 0
    ans2 = ""
    for i in mid:
        if i == ")" and count <= num:
            ans += 1
            ans2 += " "
        else:
            ans2 += i
        count += 1
    print(ans)
    if not ans2.count(")"):
        print("None.")
    else:
        print("There are still some left.")
    print(top)
    print(ans2)
    print(under)
main()
