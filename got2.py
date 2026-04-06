"""."""
def main():
    """."""
    n = int(input())
    x = []
    y = {}
    for i in range(0,2*n+1):
        word = input()
        x.append(word)
    for j in range(1,2*n+1,2):
        name = x[j+1]
        value = x[j]
        y[name] = value
    print(f"Goku's Shopping List: {y}")
main()
