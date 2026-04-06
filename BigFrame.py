"""BigFrame"""
def more(a,b):
    """find more"""
    if a > b:
        return a
    else:
        return b

def main():
    """BigFrame"""
    word1 = input()
    word2 = input()
    word3 = input()
    word4 = input()
    word5 = input()
    ans = more(len(word1),more(len(word2),more(len(word3),more(len(word4),len(word5)))))
    for i in range(7):
        if not i or i == 6:
            for i in range(ans+4):
                print("*",end = "")
        elif 1< i:
            print(word1)