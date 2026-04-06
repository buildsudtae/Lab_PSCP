"""BTU"""
def btu1(area):
    """first area"""
    if 100<= area <=150:
        return 5000
    if 151<= area <=250:
        return 6000
    if 251 <= area <= 300:
        return 7000
    if 301<= area <=  350:
        return 8000
    if 351<= area <=400:
        return 9000
    if 401 <= area <= 450:
        return 10000
    if 451<= area <=550:
        return 12000
    if 551<= area <= 700:
        return 14000
    if 701<= area <=1000:
        return 18000
    return 0

def btu2(area):
    """second area"""
    if 1001<= area <=1200:
        return 21000
    if 1201 <= area <= 1400:
        return 23000
    if 1401<= area <= 1500:
        return 24000
    if 1501<= area <=2000:
        return 30000
    if 2001<= area <=2500:
        return 34000
    return 0

def main():
    """BTU"""
    area = int(input())
    height = int(input())
    people = int(input())
    hot = input()
    sun = input()
    total = 0
    if area > 1000:
        total += btu2(area)
    else:
        total += btu1(area)
    if height > 8:
        total += (height-8)*1000
    if people >2:
        total += (people-2)*600
    if hot == "kitchen":
        total += 4000
    if sun == "facing the sun":
        total += (total*10)/100
    if sun == "shaded":
        total -= (total*10)/100
    print(int(total))
main()
