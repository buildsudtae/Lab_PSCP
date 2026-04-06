"""Seeker"""
def main():
    """Seeker"""
    text = input()
    x = ""
    totalsum = 0
    for i in text:
        if i.isnumeric():
            x += i
        else:
            if x:
                totalsum += int(x)
                x = ""
    if x:
        totalsum += int(x)
        x = ""
    print(totalsum)
main()
