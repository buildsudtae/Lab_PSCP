"""CuteCat CuteFox"""
def findid(x):
    """find id cat and fox"""
    return int(x[4:-1])
def main():
    """CuteCat CuteFox"""
    n = int(input())
    cat = {}
    fox = {}
    countcat = 0
    countfox = 0
    for _ in range(n):
        what = input().strip()[1:-1].split(" : ")
        name = what[0].strip('"')
        code = what[1].strip('"')
        if "Garfield" in name or "Cat01" in code:
            countcat += 1
        if "Fubuki" in name or "Fox01" in code:
            countfox += 1
        if "Cat" in what[1]:
            cat.update({name: code})
        else:
            fox.update({name: code})
    if not countcat:
        cat.update({"Garfield" : "Cat01"})
    if not countfox:
        fox.update({"Fubuki" : "Fox01"})
    print(f"Cat : {len(cat)}")
    print(f"Fox : {len(fox)}")
    for i,j in sorted(cat.items(), key=lambda x: findid(x[1])):
        print(f"{i} : {j}")
    for i,j in sorted(fox.items(), key=lambda x: findid(x[1])):
        print(f"{i} : {j}")
main()
