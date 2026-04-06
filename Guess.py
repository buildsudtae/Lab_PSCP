"""Guess"""
def main():
    """Guess"""
    more = []
    less = []
    ans = ""
    while True:
        guess = input()
        if guess == "END":
            break
        if "YES" in guess and "=" in guess:
            ans = guess[2:-4])z
            return
        if "YES" in guess and ">" in guess:
            more.append(guess[2:-4])
        elif "YES" in guess and "<" in guess:
            less.append(guess[2:-4])
    more.sort()
    less.sort()
    if more and less:
        first = int(more[0])+1
        last = int(less[0])
        for i in range(first,last):
            ans += str(i)+" "
    elif more and not less:
        first = int(more[0])+1
        for i in range(first):
            ans += str(i)+" "
    elif not more and less:
        last = int(less[0])
        for i in range(last):
            ans += str(i)+" "
    print(ans[:-1])
main()
