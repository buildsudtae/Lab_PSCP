"""Heads and Legs"""
def main():
    """Heads and Legs"""
    allanimal = int(input())
    leg = int(input())
    rabbit = (leg-2*allanimal)/2
    bird = allanimal - rabbit
    if rabbit < 0 or bird < 0 or leg%2:
        print("Impossible")
    else:
        print(f"{int(rabbit)} {int(bird)}")
main()
