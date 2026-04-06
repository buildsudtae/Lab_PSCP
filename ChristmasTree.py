"""ChristmasTree"""
def main():
    """ChristmasTree"""
    leaf = int(input())
    trunk = int(input())
    leaf2 = leaf
    start = 1
    for _ in range(leaf):
        print(" "*(leaf-1),end = "")
        print("*"*start)
        start += 2
        leaf -= 1
    for _ in range(trunk):
        print(" "*(leaf2-2),end = "")
        print("-"*3)
main()
