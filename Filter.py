"""Filter"""
import json
def main():
    """Filter"""
    list_score = json.loads(input())
    score = float(input())
    list_score2 = dict(sorted(list_score.items()))
    count = 0
    for i,j in list_score2.items():
        if j >= score:
            print(f"{i}	{j:.2f}")
            count += 1
    if not count:
        print("Nope")
main()
