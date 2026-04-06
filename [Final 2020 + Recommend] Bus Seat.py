"""[Final 2020 + Recommend] Bus Seat"""
def main():
    """[Final 2020 + Recommend] Bus Seat"""
    row = int(input())
    collum = int(input())
    want = int(input())
    count = 0
    seat = [[0 for _ in range(collum)] for _ in range(row)]
    for i in range(row):
        for j in range(collum):
            seat[i][j] += i+(j*row)+1
    for i in range(row):
        for j in range(collum):
            if seat[i][j] == want:
                seat[i][j] = "XX"
    seat.reverse()
    print(seat)
    for i in seat:
        for j in i:
            print(f"{j:02} ",end = "")
        print()
        count += 1
        if not count%2 and count != row:
            print()
main()
