"""Parity"""
def main():
    """Parity"""
    num = input()
    evenorodd = input()
    count1 = 0
    for i in num:
        if i == "1":
            count1 += 1
    if evenorodd == "Even":
        if count1 % 2:
            print(num + "1")
        else:
            print(num + "0")
    elif evenorodd == "Odd":
        if count1 % 2:
            print(num + "0")
        else:
            print(num + "1")
main()
