"""Stuttering"""
def main():
    """Stuttering"""
    text = input().split()
    ans = []
    for i in range(len(text)):
        if not i:
            ans.append(text[i])
        elif text[i] != text[i-1]:
            ans.append(text[i])
        elif text[i] == text[i-1]:
            continue
    print(" ".join(ans))
main()
