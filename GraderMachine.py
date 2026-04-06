"""GraderMachine"""
def main():
    """find even number and sum of those"""
    start = int(input())
    stop = int(input())
    ANS = ""
    ANS2 = 0
    if start < stop:
        for i in range(start,stop+1):
            if not i%2:
                ANS2 += i
                ANS += str(i)
                ANS += " "
    else:
        for i in range(start,stop-1,-1):
            if not i%2:
                ANS2 += i
                ANS += str(i)
                ANS += " "
    print(f"pass : {ANS}")
    print(f"Sum : {ANS2}")
main()
