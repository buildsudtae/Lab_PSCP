"""PickThem"""
def main():
    """PickThem"""
    num = input()
    my_list = num[1:-1].split(", ")
    count = 0
    for i in my_list:
        if not int(i) % 2:
            print(i)
            count += 1
    if not count:
        print("Nope")
main()
