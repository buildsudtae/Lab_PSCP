"""Alcohol"""
def main():
    """Alcohol"""
    gender = input()
    weight = float(input())
    carcer = input()
    cc = float(input())
    alcohol = float(input())
    can = int(input())
    hour = int(input())
    valcohol = ((alcohol*cc)/100)*can
    if carcer == "No":
        print("Not Safe")
    elif gender == "Male":
        drink = ((valcohol)/(weight*0.68*10)*1000)-(15*hour)
        if drink > 50:
            print("Not Safe")
        else:
            print("Safe")
    elif gender == "Female":
        drink = ((valcohol)/(weight*0.55*10)*1000)-(15*hour)
        if drink > 50:
            print("Not Safe")
        else:
            print("Safe")
main()
