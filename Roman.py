"""Roman"""
def main():
    """Roman"""
    num = {
        "I" : 1,
        "V" : 5,
        "X" : 10,
        "L" : 50,
        "C" : 100,
        "D" : 500,
        "M" : 1000
    }
    number = input()[::-1]
    count = 0
    for i in number:
        if count < num[i]:
            count += num[i]
        else:
            count -= num[i]
    print(count)
main()
