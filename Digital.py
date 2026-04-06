"""Digital"""
def main():
    """Digital"""
    name = input()
    konthai = input()
    uthai = input()
    age = float(input())
    incomeperyear = float(input())
    bank = float(input())
    age = age >= 16
    bank = bank <= 500000
    incomeperyear = incomeperyear <= 840000
    konthai = konthai in ("True","Yes")
    uthai = uthai in ("True","Yes")
    if konthai and uthai and age and incomeperyear and bank:
        print(f"Congratulations! {name} is qualified to \
receive a digital wallet amount of 10,000 baht, \
sponsored by all taxpayers in Thailand.")
    else:
        print(f"Unfortunately, {name} is not qualified.")
main()
