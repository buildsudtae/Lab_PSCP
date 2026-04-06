"""LineSorting"""
def main():
    """LineSorting"""
    num = int(input())
    my_list = []
    for i in range(num):
        text = input()
        my_list.append(text)
    my_list.sort(key=len)
    for i in my_list:
        print(i)
main()
