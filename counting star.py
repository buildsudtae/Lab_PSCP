"""Counting Stars"""
def main():
    """Counting Stars"""
    sky = input()
    constellation = 0
    comet = 0
    shooting_star = 0
    what = ""
    for i in sky:
        what += i
        if "**" in what:
            what = ""
            constellation += 1
        elif "*/" in what:
            what = ""
            shooting_star += 1
        elif "~*" in what:
            what = ""
            comet += 1
        elif "*~" in what:
            what = ""
            comet += 1
    if not constellation and not comet and not shooting_star:
        print("Tonight is a quiet night.")
    else:
        print(f"constellation: {constellation}")
        print(f"comet: {comet}")
        print(f"shooting star: {shooting_star}")
main()
