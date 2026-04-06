"""HideAndSeek"""
def main():
    """Loop"""
    start = int(input())
    stop = int(input())
    d = int(input())
    for i in range(start,stop,d):
        print(i)
main()
