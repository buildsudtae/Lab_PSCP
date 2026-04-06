"""Bad Keyboard"""
def main():
    """Bad Keyboard"""
    txt = input()
    ans = ""
    for i in txt:
        if i == "i":
            ans += "o"
        elif i == "o":
            ans += "i"
        elif i == "I":
            ans += "O"
        elif i == "O":
            ans += "I"
        else:
            ans += i
    print(ans)
main()
