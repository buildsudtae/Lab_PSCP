"""."""
import math
def main():
    """."""
    a,b,c,d = float(input()), float(input()),float(input()),float(input())
    f,g,h,i = float(input()),float(input()),float(input()),float(input())

    place , speed1 = first_runner(a,b,c,d,f,g,h,i)
    place2  ,speed2 = second_runner(a,b,c,d,f,g,h,i,speed1)
    place3 = third_runner(a,b,c,d,f,g,h,i,speed2)
    print(place, place2, place3)

def first_runner(a,b,c,d,f,g,h,i):
    """find first runner"""
    place = 0
    count = 0
    speed = math.inf
    for k in (a,b,c,d,f,g,h,i):
        count += 1
        if k < speed:
            speed = k
            place = count
    return place, speed
def second_runner(a,b,c,d,f,g,h,i,speed1):
    """find second runner"""
    place = 0
    count = 0
    speed = math.inf
    for j in (a,b,c,d,f,g,h,i):
        count += 1
        if speed1 < j < speed:
            speed = j
            place = count
    return place, speed
def third_runner(a,b,c,d,f,g,h,i,speed2):
    """find third runner"""
    place = 0
    count = 0
    speed = math.inf
    for k in (a,b,c,d,f,g,h,i):
        count += 1
        if speed2 < k < speed:
            speed = k
            place = count
    return place
main()
