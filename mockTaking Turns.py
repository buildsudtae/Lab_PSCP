"""Taking Turns"""
import json
def main():
    """Taking Turns"""
    num = json.loads(input())
    num2 = [int(x) for x in num]
    ans = []
    lennum = len(num2)
    for i in range(lennum//2,0,-1):
        ans.append(num[i])
        ans.append(num[abs(i)])
    print(ans)
main()
