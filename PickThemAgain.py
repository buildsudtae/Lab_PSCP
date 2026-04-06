"""PickThemAgain"""
def main():
    """PickThemAgain"""
    num = input().split()
    num.reverse()
    count = 0
    for i in num:
        if not int(i)%5 or not int(i)%3:
            print(i)
            count += 1
    if not count:
        print("Nope")
main()
