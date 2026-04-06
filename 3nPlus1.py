"""3nPlus1"""
def main():
    """3nPlus1"""
    count = 1
    while True:
        num = int(input())
        if not num:
            break
        while True:
            if num == 1:
                print(count)
                count = 1
                break
            if not num%2:
                num = num/2
            else:
                num = num*3+1
            count += 1
main()
