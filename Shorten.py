"""Shorten"""
def main():
    """Shorten"""
    status = "start"
    prev = None
    while True:
        x = int(input())
        if status == "start" and x == -1:
            break
        if status == "wait" and x == -1:
            print("-",prev,sep="",end="")
            break
        if status == "start" and prev is None:
            print(x,end="")
        elif status == "start" and x-prev == 1:
            status = "wait"
        elif status == "start" and x-prev != 1:
            print(",",x,end="")
        elif status == "wait" and x-prev != 1:
            print("-"+str(prev)+",",x,end="")
            status = "start"
        prev = x
main()
