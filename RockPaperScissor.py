"""RockPaperScissor"""
def main():
    """RockPaperScissor"""
    process = input()+"1" #เพื่อที่จะรันลูปให้ได้ครบทุกตัว
    a = 0
    b = 0
    count = 0
    word = ""
    for i in process:
        if count == 2:
            if word == "SP":
                a += 1
                word = i
                count = 1
            elif word == "PR":
                a += 1
                word = i
                count = 1
            elif word == "RS":
                a += 1
                word = i
                count = 1
            elif word == "PS":
                b += 1
                word = i
                count = 1
            elif word == "RP":
                b += 1
                word = i
                count = 1
            elif word == "SR":
                b += 1
                word = i
                count = 1
            else:
                word = i
                count = 1
        else:
            word += i
            count += 1
    if a>b:
        print(f"A win {a}-{b}")
    elif a<b:
        print(f"B win {b}-{a}")
    else:
        print(f"DRAW {a}")
main()
