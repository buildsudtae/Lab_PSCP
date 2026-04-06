"""Amefuri Plus"""
def moring(x):
    """any weather in moring"""
    wet = 0
    if x in ("C","c"):
        wet = -0.50
    elif x in ("N","n"):
        wet = -1.00
    elif x in ("W","w"):
        wet = -1.50
    elif x in ("R","r"):
        wet = 2.00
    elif x in ("S","s"):
        wet = 3.00
    return wet

def night(x):
    """any weather in night"""
    wet = 0
    if x in ("C","c"):
        wet = -0.25
    elif x in ("N","n"):
        wet = -0.50
    elif x in ("W","w"):
        wet = -0.75
    elif x in ("R","r"):
        wet = 2.00
    elif x in ("S","s"):
        wet = 3.00
    return wet

def main():
    """Amefuri Plus"""
    start_hour = int(input())
    weather = input().strip()
    wetness = 8.0
    for i, condition in enumerate(weather):
        current_hour = (start_hour + i) % 24
        if wetness <= 0:
            print("Dry")
            return
        if condition in ("H", "h"):
            print("Lost")
            return
        if 6 <= current_hour < 18:
            wetness += moring(condition)
        else:
            wetness += night(condition)
        wetness = max(0, min(wetness, 16))
    if wetness <= 0:
        print("Dry")
    else:
        print(f"Still Wet (Wet Level: {wetness:.02f})")
main()
