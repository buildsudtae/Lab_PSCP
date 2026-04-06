"""."""
def main():
    """."""
    word = input()
    x = word.split()
    y = []
    for i in x:
        if i[1:].islower():
            b = i.upper()
            y.append(b)
        else:
            b = i.swapcase()
            y.append(b)
    print(" ".join(y))
main()
