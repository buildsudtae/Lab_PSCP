"""[Recommend] PrasomSib"""
def main():
    """[Recommend] PrasomSib"""
    num = input()
    lennum = len(num)
    count = 0
    for i in range(lennum):
        total = 0
        for j in range(i, lennum):
            total += int(num[j])
            if total == 10:
                count += 1
                break
            if total > 10:
                break
    print(count)
main()
