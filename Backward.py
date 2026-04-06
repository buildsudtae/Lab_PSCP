"""Backward"""
def main():
    """Backward"""
    my_list = []
    while True:
        text = input()
        if text == "NULL":
            break
        my_list.append(text)
    my_list.reverse()
    for i in my_list:
        print(i)
main()
