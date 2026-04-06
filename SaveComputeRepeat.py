"""."""
def main():
    """."""
    start_here = 492137954293754252786
    mill = start_here
    sec = mill//1000
    mill = mill%1000
    minute = sec//60
    sec = sec%60
    hours = minute//60
    minute = minute%60
    days = hours//24
    hours = hours%24
    print(f"{days} {hours} {minute} {sec} {mill}")
main()
