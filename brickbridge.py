"""."""
def main():
    """."""
    a = int(input())
    b = int(input())
    goal = int(input())
    if goal > a+(5*b):
        print(-1)
    else:
        x = goal//5
        if x <= b:
            ans = goal - (x*5)
            if ans > a:
                print(-1)
            else:
                print(ans)
        elif x > b:
            ans = goal-(b*5)
            print(ans)
main()
