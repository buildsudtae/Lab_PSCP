"""Easy Histogram No Dict"""
def main():
    """Easy Histogram No Dict"""
    text = input()
    word = []
    for i in text:
        if i not in word and not i.isspace():
            word.append(i)
    word.sort(key= lambda x:(x.lower(),x.isupper()))
    for i in word:
        print(f"{i} = {text.count(i)}")
main()
