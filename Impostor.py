"""Impostor"""
import json
def main():
    """Impostor"""
    dictstartplayer = {}
    listvote = []
    while True:
        player = input()
        if player == "Start":
            break
        dictstartplayer.update(json.loads(player))
    while True:
        vote = input()
        if vote == "End":
            break
        listvote.append(vote)
    listvote.sort()
    dictstartplayer2 = dict(sorted(dictstartplayer.copy().items()))
    for i in listvote:
        if i in dictstartplayer2:
            dictstartplayer2.pop(i)
    count = list(dictstartplayer2.values()).count("Impostor")
    print(f"{count} Impostor Remains")
    print("***Alive***")
    for i,j in dictstartplayer2.items():
        print(f"{i} : {j}")
    print("***Dead***")
    for i in listvote:
        print(f"{i} : {dictstartplayer[i]}")
main()
