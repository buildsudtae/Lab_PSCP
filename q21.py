"""."""
def main():
    """."""
    num = input()
    command = input()
    if command == "low to high":
        num2 = num.split()
        ans = sorted(num2)
        sep = " "
        print(sep.join(ans))
    elif command == "high to low":
        num2 = num.split()
        ans = sorted(num2, reverse=True)
        sep = " "
        print(sep.join(ans))
main()