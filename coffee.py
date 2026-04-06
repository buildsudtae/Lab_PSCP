"""Coffee"""
def main():
    """Coffee"""
    a = float(input())
    b = float(input())
    c = float(input())
    d = float(input())
    e = int(input())
    totalpro1 = a + (e-1) * a * (1-b/100)
    totalpro2 = a*e
    if totalpro2 >= d:
        totalpro2 = totalpro2*(1-c/100)
    if totalpro2 > totalpro1:
        print("1")
        print(f"{totalpro1:.2f}")
    else:
        print("2")
        print(f"{totalpro2:.2f}")
main()
