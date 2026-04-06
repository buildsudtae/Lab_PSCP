"""Muddled Menu"""
def main():
    """Muddled Menu"""
    mylist = []
    while True:
        order = input()
        if order == "DONE":
            break
        if order == "CLOSED":
            mylist = []
            break
        if order[-1] == "N":
            mylist.append(order[:-3])
        elif order[-2:].isnumeric():
            locate = int(order[-2:])-1
            mylist.insert(locate,order[:-4])
        elif order[-1].isnumeric():
            locate = int(order[-1])-1
            mylist.insert(locate,order[:-3])
        elif "Can't do" in order:
            what = order.find(":")
            command = order[what + 2:]
            if command in mylist:
                mylist.remove(command)
        elif "SOMETHING'S WRONG" in order:
            mylist = []
    print(f"Full Course: {mylist}",end=" ")
    print(f"Reversed: {list(reversed(mylist))}")
main()
