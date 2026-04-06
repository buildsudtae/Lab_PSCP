"""Helloooo"""
def main():
    """Helloooo"""
    word = input()
    a = ("a","e","i","o","u")
    reversedword = word[::-1]
    result = ""
    for i in reversedword:
        if i in a:
            x = reversedword[reversedword.find(i)+1:]
            result += i*4+x
            break
        result += i
    print(result[::-1])
main()
