"""Nearer"""
def main():
    """Nearer"""
    alice = int(input())
    bob = int(input())
    icecream = int(input())
    distance1 = abs(icecream - alice)
    distance2 = abs(icecream - bob)
    if distance1 > distance2:
        print(f"Bob {distance2}")
    elif distance2 > distance1:
        print(f"Alice {distance1}")
    else:
        print(f"Sundaes {distance1}")
main()
