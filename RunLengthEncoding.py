"""Run Length Encoding"""
def main():
    """Run Length Encoding"""
    txt = input()
    ans = ""
    for i in txt:
        if i in ans or not ans:
            ans += i
        else:
            print(f"{len(ans)}{ans[0]}",end ="")
            ans = ""
            ans += i
    print(f"{len(ans)}{ans[0]}")
main()
