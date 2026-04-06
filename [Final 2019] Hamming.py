"""[Final 2019] Hamming"""
def main():
    """[Final 2019] Hamming"""
    firstword = input()
    secondword = input()
    count = 0
    dee = len(firstword)
    for i in range(dee):
        if firstword[i] != secondword[i]:
            count += 1
    print(count)
main()
