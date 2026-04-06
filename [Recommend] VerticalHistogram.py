"""[Recommend] VerticalHistogram"""
def main():
    """[Recommend] VerticalHistogram"""
    text = list(input().replace(" ",""))
    text.sort()
    myword = {}
    keymyword = myword.keys()
    for i in text:
        if i not in keymyword and i.isalpha():
            myword[i] = 1
        elif i in keymyword and i.isalpha():
            myword[i] += 1
    most = max(myword.values())
    for i in range(most,0,-1):
        print(f"{i:2}  ",end = "")
        for _,j in myword.items():
            if j >= i:
                print("* ",end = "")
            else:
                print("  ",end = '')
        print()
    print('    '+" ".join(x for x,_ in myword.items()))
main()
