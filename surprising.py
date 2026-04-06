"""."""
def main():
    """."""
    total = float(input())
    highest = float(input())
    ans = highest-max(0,total-2*highest)
    if ans>2:
        print("Surprising")
    else:
        print("Not surprising")
main()
