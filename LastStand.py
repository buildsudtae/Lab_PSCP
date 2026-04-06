"""LastStand"""
def main():
    """LastStand"""
    num = input()
    my_list = num[1:-1].split(",")
    for i in my_list:
        print(i[-1])
main()
