"""[Final 2019] WPM"""
def kid(wpm):
    "kid"
    if wpm < 11:
        print("Very Slow")
    elif wpm <=20:
        print("Slow")
    elif wpm <= 30:
        print("Average")
    elif wpm <= 40:
        print("Fast")
    else:
        print("Very Fast")

def adults(wpm):
    "adults"
    if wpm < 26:
        print("Very Slow")
    elif wpm <=35:
        print("Slow/Beginner")
    elif wpm <= 45:
        print("Intermediate/Average")
    elif wpm <= 65:
        print("Fast/Advanced")
    elif wpm <= 80:
        print("Very Fast")
    else:
        print("Insane")

def main():
    """[Final 2019] WPM"""
    gen = input()
    wpm = int(input())
    if gen == "Kids":
        kid(wpm)
    else:
        adults(wpm)
main()
