"""Easy Histogram"""
def main():
    """Easy Histogram"""
    text = input()
    word = []
    word2 = {}
    keyword2 = word2.keys()
    for i in text:
        if i not in word and not i.isspace():
            word.append(i)
    word.sort(key= lambda x:(x.lower(),x.isupper()))
    for i in word:
        if i not in keyword2:
            word2[i] = 0
    for i in text:
        if i in keyword2:
            word2[i] += 1
    for i,j in word2.items():
        print(f"{i} = {j}")
main()
