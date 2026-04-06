"""Water"""
def main():
    """Water"""
    month = int(input())
    a = float(input())
    morewater = float(input())
    c = float(input())
    freewater = float(input())
    total = 0
    for _ in range(month):
        thismonth = 0
        water = float(input())
        if water > morewater:
            thismonth += (water-morewater)*c+(morewater*a)
        elif water <= morewater:
            thismonth += water *a
        if thismonth <= freewater:
            thismonth = 0
        total += thismonth
    print(f"{total:.2f}")
main()
