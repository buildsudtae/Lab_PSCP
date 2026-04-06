"""GradeIII"""
import math
def main():
    """GradeIII"""
    subject = int(input())
    ans = 0
    for _ in range(subject):
        score = float(input())
        if 95 <= score < 100:
            ans += 4.00
        elif 90 <= score <95:
            ans += 3.50
        elif 85 <= score <90:
            ans += 3.00
        elif 80 <= score <85:
            ans += 2.50
        elif 75 <= score <80:
            ans += 2.00
        elif 70 <= score <75:
            ans += 1.50
        elif 65 <= score <70:
            ans += 1.00
        elif 60 <= score <65:
            ans += 0.50
        elif 0 <= score <60:
            ans += 0
    ans2 = ans/subject
    ans3 = math.floor(ans2*100)/100
    print(f"{ans3:.2f}")
main()
