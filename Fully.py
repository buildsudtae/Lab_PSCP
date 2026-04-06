"""B-Fully pair"""
def main():
    """B-Fully pair"""
    txt = input()[::-1]
    ans = ""
    for i in txt:
        if i in ans:
            ans = ans.replace(i,"",1)
        else:
            ans += i
    if not ans:
        print("fully paired")
    else:
        print(ans[::-1])
main()
