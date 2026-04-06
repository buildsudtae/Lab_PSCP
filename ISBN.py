"""ISBN"""
def main():
    """ISBN"""
    num = input().split("-")
    check = num[-1]
    num.pop()
    num2 = "".join(num)
    n = 10
    sum_num = 0
    for i in num2:
        sum_num += int(i)*n
        n -= 1
    x = -(sum_num)%11
    if x == 10:
        x = "X"
    if str(x) == check:
        print("Yes")
    else:
        print(f"No {x}")
main()
