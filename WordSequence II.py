"""WordSequence II"""
def main(word1,word2):
    """WordSequence II"""
    lenword = max(len(word1),len(word2))
    for i in range(lenword+1):
        print(word2[:i]+word1[i:])
main(input(),input())
