"""Bonus"""
def main():
    """Bonus"""
    salary = int(input())
    year = int(input())
    month = int(input())
    if month >= 10:
        year += 1
        month = 0
    if year > 20:
        year = 20
    bonus = salary * year
    if bonus > 1000000:
        bonus = 1000000
    elif bonus < 5000:
        bonus = 5000
    print(int(bonus))
main()
