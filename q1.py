"""."""
def main():
    """."""
    a = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    word = input()
    word2 = word.upper()
    ans = ""
    for i in word2:
        if i.isalpha():
            b = a.index(i)
            locate = b+13
            if locate > 26:
                locate2 = locate - 26
                ans += a[locate2]
            else:
                ans += a[locate]
        else:
            ans += i
    print(ans)
main()