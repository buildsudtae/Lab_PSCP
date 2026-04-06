"""[Final 2019] Pro"""
def main():
    """[Final 2019] Pro"""
    x = int(input())
    y = int(input())
    a = int(input())
    z = int(input())
    paypro = (z//x)*y
    pay = z-(x*(z//x))
    print(a*(paypro+pay))
main()
