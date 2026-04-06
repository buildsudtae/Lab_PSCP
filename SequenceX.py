"""SequenceX"""
def main():
    """Sequence X"""
    num = int(input())
    num2 = num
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
    for i in range(1,num):
        for _ in range(1):
            print("   "*i,end ="")
        for y in range(1,num2):
            print(f"{y:02} ",end = "")
        for b in range(num2-2,0,-1):
            print(f"{b:02} ",end = "")
        print()
        num2 -= 1
main()
