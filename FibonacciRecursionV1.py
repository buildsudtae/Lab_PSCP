"""FibonacciRecursionV1"""
def find(n):
    """find Fibonacci"""
    if not n:
        return 0
    if n == 1:
        return 1
    return find(n-1) + find(n-2)

def main():
    """FibonacciRecursionV1"""
    n = int(input())
    print(find(n))
main()
