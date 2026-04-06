"""PhoneNumber"""
def main():
    """PhoneNumber"""
    phone = input()
    kind = input()
    if len(phone) == 9 and kind == "Domestic":
        print(f"{phone[0]} {phone[1:5]} {phone[5:]}")
    elif len(phone) == 9 and kind == "International":
        print(f"+66 {phone[1:5]} {phone[5:]}")
    elif len(phone) == 10 and kind == "Domestic":
        print(f"{phone[0:2]} {phone[2:6]} {phone[6:]}")
    elif len(phone) == 10 and kind == "International":
        print(f"+66{phone[1]} {phone[2:6]} {phone[6:]}")
main()
