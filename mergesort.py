"""DocString"""
def merge_2(arr):
    """DocString"""
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left_half = merge_2(arr[:mid])
    right_half = merge_2(arr[mid:])
    return merge(left_half, right_half)

def merge(left, right):
    """DocString"""
    arr = []
    while left and right:
        if left[0] < right[0]:
            arr.append(left.pop(0))
        else:
            arr.append(right.pop(0))
    arr.extend(left if left else right)
    return arr

def main():
    """[Final 2019]"""
    numbers = []
    while True:
        num = input()
        if num == "END":
            break
        numbers.append(int(num))
    allnumbers = merge_2(numbers)
    for i in allnumbers:
        print(i)
main()
