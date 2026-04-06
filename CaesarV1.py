"""CaesarV1"""
def main():
    """CaesarV1"""
    s = int(input())
    text = input()
    result = ""
    for i in text:
        if i.isalpha():
            shift = s % 26
            if i.isupper():
                result += chr((ord(i) - 65 + shift)%26 + 65)
            elif i.islower():
                result += chr((ord(i) - 97 + shift)%26 + 97)
        else:
            result += i
    print(result)
main()
