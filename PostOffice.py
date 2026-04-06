"""Post Office"""
def main():
    """Post Office"""
    envelop = int(input())
    package = int(input())
    ans_envelop = 0
    ans_package = 0
    for _ in range(envelop):
        weight = float(input())
        if 0 <= weight <= 10:
            ans_envelop += 16
        elif 10 < weight <= 20:
            ans_envelop += 18
        elif 20 < weight <= 100:
            ans_envelop += 23
        elif 100 < weight <= 250:
            ans_envelop += 28
        elif 250 < weight <= 500:
            ans_envelop += 33
        elif 500 < weight <= 1000:
            ans_envelop += 48
        elif 1000 < weight <= 2000:
            ans_envelop += 68
        ans_envelop += 13
    for _ in range(package):
        weight = float(input())
        if 0 <= weight <= 500:
            ans_package += 45
        elif 500 < weight <= 1000:
            ans_package += 55
        elif 1000 < weight <= 2000:
            ans_package += 70
        ans_package += 15
    print(int(ans_envelop + ans_package))
main()
