"""lift"""
def main():
    """lifter"""
    num = int(input())
    overweight = float(input())
    countweight = 0
    countunder12 = False
    countageover12 = False
    for _ in range(num):
        age = int(input())
        weight = float(input())
        countweight += weight
        if age >= 12:
            countageover12 = True
        else:
            countunder12 = True
    if countunder12 and not countageover12:
        print("Not Safe")
    elif countweight > overweight:
        print("Not Safe")
    else:
        print("Safe")
main()
