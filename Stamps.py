"""Stamps"""
def main():
    """Stamps"""
    num = int(input())
    eat = int(input())
    get_stamps = int(input())
    stamps_pro = int(input())
    reduce = int(input())
    total_price = 0
    total_stamps = 0
    for _ in range(num):
        bill = int(input())
        while total_stamps >= stamps_pro and bill > 0:
            total_stamps -= stamps_pro
            bill -= reduce
        if bill < 0:
            bill = 0
        total_price += bill
        if bill >= eat:
            total_stamps += (bill // eat) * get_stamps
    print(total_price)
    print(total_stamps)
main()
