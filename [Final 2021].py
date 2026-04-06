"""[Final 2021] เห็นทะเลยังเป็นหน้าเธอ มันละเมอคิดถึงเธอทุกที"""
def main():
    """[Final 2021] เห็นทะเลยังเป็นหน้าเธอ มันละเมอคิดถึงเธอทุกที"""
    name = input()
    myshark = {
        "THE SHALLOW ZONE" : "BULL SHARK",
        "THE TWILIGHT ZONE" : ("GREAT WHITE SHARK","CHAIN CATSHARK","GUMMY SHARK",\
                               "BLUE SHARK","MAKO SHARK"),
        "THE MIDNIGHT ZONE" : ("FRILLED SHARK","GOBLIN SHARK","SIXGILL SHARK",\
                               "GREENLAND SHARK","COOKIECUTTER SHARK"),
        "THE ABYSSAL ZONE" : ("MEGAMOUTH SHARK")
    }
    found = False
    for zone, sharks in myshark.items():
        if isinstance(sharks, tuple):
            if name in sharks:
                print(zone)
                found = True
                break
        elif name == sharks:
            print(zone)
            found = True
            break
    if not found:
        print("ZONE JAI MA KLUNG RAK DUAY KAN MAI.")
main()
