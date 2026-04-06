"""MAC"""
def main():
    """Mac"""
    text = input()
    x = "A","a","B","b","C","c","D","d","E","e","F","f"
    y = ".","-",":"
    ans = ""
    for i in text:
        if i in x or i.isnumeric() or i in y:
            ans = "VALID"
        else:
            ans = "ERROR"
            break
    if ans == "ERROR":
        print(ans)
    else:
        if text[2::3] == "-----" and not "." in text and not ":" in text:
            ans = "VALID 1"
        elif text[2::3] == ":::::" and not "." in text and not "-" in text:
            ans = "VALID 2"
        elif text[4::5] == ".." and not ":" in text and not "-" in text:
            ans = "VALID 3"
        else:
            ans = "ERROR"
        print(ans)
main()
