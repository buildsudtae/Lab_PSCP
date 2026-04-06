"""Books"""
import math
def main():
    """Books"""
    n = int(input())
    k = int(input())
    x = int(input())
    y = int(input())
    count_book = 0
    count_page = 0
    day = 0
    i = 0
    calculator = (math.ceil(((x+i)/(y+i))*k))
    while True:
        if count_book == n:
            print(day)
            return
        if calculator >= k:
            break
        while True:
            if count_page >= k:
                count_page = 0
                count_book += 1
                break
            count_page += calculator
            i += 1
            day += 1
            calculator = (math.ceil(((x+i)/(y+i))*k))
    ans = (n-count_book)+day
    print(ans)
main()
