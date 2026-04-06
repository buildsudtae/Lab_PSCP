"""PH"""
def main(ph):
    """PH"""
    if 0 <= ph < 7:
        print("acidic")
    elif ph == 7:
        print("neutral")
    elif 14 >= ph > 7:
        print("akaline")
    else:
        print("error")
main(float(input()))
