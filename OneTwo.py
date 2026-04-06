"""OneTwo"""
def main():
    """OneTwo"""
    num = int(input())
    s = ["1","2"]
    for i in range(2,num):
        s.append(s[i-1]+s[i-2])
    if num == 1:
        print(1)
    else:
        print(s[-1])
main()
