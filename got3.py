"""."""
def main():
    """."""
    n = int(input())
    x = []
    y = {}
    for i in range(0,2*n+1):
        word = input()
        x.append(word)
    for j in range(0,2*n+1,2):
        name = x[j]
        num = x[j+1]
        if name in y:
            y[name] += num
        else:
            y[name] = num
    print("My Hopper has a list item:")
    for name,value in y.items():
        print(f"{name} : {value}")
main()