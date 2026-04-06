"""ValidVar"""
def main():
    """ValidVar"""
    n = int(input())
    for _ in range(n):
        word = input()
        if word in ("if", "else", "elif", "while", "for", "True", "False", "continue", "break",
"return", "is", "in", "and", "or", "from", "as", "pass", "not", "def", "None") \
or not word.isidentifier():
            print("Invalid")
        else:
            print("Valid")
main()
