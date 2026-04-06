"""LetterFrequency"""
def main(word):
    """LetterFrequency"""
    mydict = {}
    keydict = mydict.keys()
    for i in word:
        if i not in keydict and i.isalpha():
            mydict[i] = 1
        elif i.isalpha():
            mydict[i] += 1
        keydict = mydict.keys()
    most = max(mydict, key=mydict.get)
    print(most)
main(input().lower())
