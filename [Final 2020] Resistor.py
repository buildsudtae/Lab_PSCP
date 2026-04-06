"""[Final 2020] Resistor"""
def main(one,two,three,four):
    """[Final 2020] Resistor"""
    first = {
        "Black" : "0",
        "Brown" : "1",
        "Red" : "2",
        "Orange" : "3",
        "Yellow" : "4",
        "Green" : "5",
        "Blue" : "6",
        "Purple" : "7",
        "Grey" : "8",
        "White" : "9"
    }
    multiply = {
        "Black" : 1,
        "Brown" : 10,
        "Red" : 100,
        "Orange" : 1000,
        "Yellow" : 10000,
        "Green" : 100000,
        "Blue" : 1000000,
        "Purple" : 10000000,
        "Gold" : 0.1,
        "Silver" : 0.01
    }
    Tolerance = {
        "Brown" : 1,
        "Red" : 2,
        "Green" : 0.5,
        "Blue" : 0.25,
        "Purple" : 0.10,
        "Grey" : 0.05,
        "Gold" : 5,
        "Silver" : 10
    }
    keyfirst = first.keys()
    keymultiply = multiply.keys()
    keyTolerance = Tolerance.keys()
    if one not in keyfirst or two not in keyfirst or three not in \
        keymultiply or four not in keyTolerance:
        print("Error")
        return
    num = int(first[one]+first[two])
    nummultiply = num * multiply[three]
    e = (nummultiply * (Tolerance[four]))/100
    print(f"{nummultiply-e:.4f}")
    print(f"{nummultiply+e:.4f}")
main(input(),input(),input(),input())
