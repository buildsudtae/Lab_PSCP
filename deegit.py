"""."""
def main():
    """."""
    func = input()
    text = input()
    if func == "str2RLE":
        word1 = ""
        count = 0
        for i in text:
            if len(word1) and i not in word1:
                print(f"{word1} {count}")
                word1 = ""
                count = 0
            elif i not in word1 and not len(word1):
                word1 += ""
                count += 1
            elif i in word1:
                count += 1
    elif func == "RLE2str":
        text2 = text.split()
        count2 = 0
        for i in text2:
            if not count2 % 2:
                print(f"{i*text2[count2+1]}")
                count2 += 1
            else:
                count2 += 1
                continue
    else:
        print("Error")
main()
