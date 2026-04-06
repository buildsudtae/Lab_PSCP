"""[Final 2020] RunGame"""
def main():
    """[Final 2020] RunGame"""
    num = input().split()
    count = 0
    for i in num:
        if int(i) < count:
            count += int(i)
        else:
            count += int(i)-count
    print(count)
main()
