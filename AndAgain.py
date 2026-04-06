"""AndAgain"""
def main():
    """AndAgain"""
    text = input().split()
    my_list = []
    count = 0
    for i in text:
        for j in i:
            if j in ("a","e","i","o","u"):
                count += 1
        if count >= 2:
            my_list.append(i.replace(".",""))
        count = 0
    my_list.sort()
    if len(my_list) > 0:
        for i in my_list:
            print(i)
    else:
        print("Nope")
main()
