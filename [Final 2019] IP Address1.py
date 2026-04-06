"""[Final 2019] IP Address"""
def main():
    """[Final 2019] IP Address"""
    ip = input().split(".")
    new = []
    if len(ip) != 4:
        print("Invalid IPv4 address")
        return
    for i in ip:
        for j in i:
            if j != "0":
                break
            i = i.replace("0","",1)
        if not i:
            i = "0"
        if not i.isdigit() or 0 > int(i) or int(i) > 255:
            print("Invalid IPv4 address")
            return
        new.append(i)
    print(".".join(new))
main()
