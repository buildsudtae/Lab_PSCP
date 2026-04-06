"""[Final 2019] Mickey"""
def main():
    """[Final 2019] Mickey"""
    n = int(input())
    mouse = []
    home = []
    for i in range(2*n):
        x = int(input())
        if i < n:
            mouse.append(x)
        else:
            home.append(x)
    mouse.sort()
    home.sort()
    time = 0
    for i in range(n):
        if abs(mouse[i] - home[i]) >time:
            time = abs(mouse[i] - home[i])
    print(time)
main()
