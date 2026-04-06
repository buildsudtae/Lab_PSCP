"""[Final 2019] T-score"""
import math
def main():
    """[Final 2019] T-score"""
    n = int(input())
    _ = int(input())
    new = []
    power2 = []
    for i in range(n):
        num = int(input())
        new.append(num)
        power2.append(num**2)
    sumx = sum(new)
    average = sumx/n
    sd = math.sqrt((n*sum(power2)-sumx**2)/(n*(n-1)))
    for i in new:
        if not sd:
            z = 0
        else:
            z = (i-average)/sd
        tscore = 50 + 10*z
        print(f"{tscore:.2f}")
main()
