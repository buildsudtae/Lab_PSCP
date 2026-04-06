"""Discount"""
def main():
    """Discount"""
    sumprice = []
    while True:
        price = input()
        if price == "ENTER":
            break
        sumprice.append(int(price))
    sumprice.sort()
    many = len(sumprice)
    freebook = 0
    if many <6:
        freebook += 0
    elif 6 <= many < 12:
        freebook += 1
    elif 12 <= many < 20:
        freebook += 2
    elif 20 <= many < 25:
        freebook += 4
    else:
        freebook += many//5
    print(sum(sumprice[freebook:]))
main()
