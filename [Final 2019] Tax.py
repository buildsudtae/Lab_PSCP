"""[Final 2019] Tax"""
def main():
    """[Final 2019] Tax"""
    year = int(input())
    cc= int(input())
    count = 0
    if cc > 1800:
        count += (cc-1800)*4
        cc = 1800
    if 600 < cc <= 1800:
        count += (cc-600)*1.5
        cc = 600
    if cc <= 600:
        count += (cc)*0.5
    if year == 6:
        count = count*(90/100)
    elif year == 7:
        count = count*(80/100)
    if year == 8:
        count = count*(70/100)
    if year == 9:
        count = count*(60/100)
    if year >= 10:
        count = count*(50/100)
    print(f"{count:.2f}")
main()
