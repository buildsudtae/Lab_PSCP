"""Sumofnumber"""
def main():
    """Sumnuber"""
    target = int(input())
    ANS = 0
    while True:
        num = int(input())
        if num == -1:
            break
        ANS += num
        if ANS == target:
            break
    print(ANS)
main()
