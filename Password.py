"""Password"""
import math
def main():
    """Password"""
    txt = input()
    r = 0
    l = len(txt)
    countlower = 0
    countupper = 0
    countnumber = 0
    countalpha = 0
    for i in txt:
        if i.islower() and not countlower:
            r += 26
            countlower += 1
        elif i.isupper() and not countupper:
            r += 26
            countupper += 1
        elif i.isnumeric() and not countnumber:
            r += 10
            countnumber += 1
        elif not i.isnumeric() and not i.isalpha() and not countalpha:
            r += 32
            countalpha += 1
    ans = math.floor(math.log(r**l,2))
    print(ans)
    if ans < 28:
        print("Very Weak")
    elif 28 <= ans <= 35:
        print("Weak")
    elif 36 <= ans <= 59:
        print("Reasonable")
    elif 60 <= ans <= 127:
        print("Strong")
    elif ans >= 128:
        print("Very Strong")
main()
