"""BootSequence"""
def main():
    """Count number"""
    num = int(input())
    ANS = ""
    for i in range(1,num+1):
        ANS += str(i)
        ANS += "_"
    print(ANS[0:-1])
main()
