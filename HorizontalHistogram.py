"""HorizontalHistogram"""
def main():
    """HorizontalHistogram"""
    text = input().replace(" ","")
    mylistlower = [x for x in text if x.islower()]
    mylistupper = [x for x in text if x.isupper()]
    mylistlower.sort()
    mylistupper.sort()
    mylistlower.extend(mylistupper)
    myword = {}
    for i in mylistlower:
        myword[i] = 0
    for i in text:
        myword[i] += 1
    for i,j in myword.items():
        x = ""
        for k in range(1,j+1):
            if not k%5:
                x += "-|"
            else:
                x += "-"
        if x[-1] == "|":
            x = x[:-1]
        print(f"{i} : {x}")
main()
