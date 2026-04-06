"""Socks"""
def main():
    """Socks"""
    sock = input()
    mysock = []
    text = ""
    for i in sock:
        if i not in text:
            word = sock.count(i)//2
            for _ in range(word):
                mysock.append(i+i)
            text += i
    mysock.sort()
    len_sock = len(mysock)
    if not len_sock:
        print("None")
        print(0)
    else:
        print(" ".join(mysock))
        print(len(mysock))
main()
