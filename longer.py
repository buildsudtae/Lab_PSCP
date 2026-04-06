"""Longer"""
import math
def main():
    """Longer"""
    r = float(input())
    a = float(input())
    b = float(input())
    circle = math.pi*2*r
    rectangle = 2*(a+b)
    ans = abs(circle-rectangle)
    if circle > rectangle:
        print("Circle is longer")
        print(f"{ans:.5f}")
    elif circle < rectangle:
        print("Rectangle is longer")
        print(f"{ans:.5f}")
    else:
        print("Equal")
        print(f"{ans:.5f}")
main()
