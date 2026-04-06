"""SequenceX"""
def main():
    """Sequence X"""
    num = int(input())
    space = (3*num)-3
    start = 1
    x  = 1
    for i in range(1,num+1):
        for _ in range(1):
            print(" "*space,end = "")
            space -= 3
        for k in range(x):
            if not k:
                start = 1
            print(f"{start:02} ",end  = "")
            start += 1
        for j in range(i-1,0,-1):
            print(f"{j:02} ", end="")
        print()
        x += 1
main()
