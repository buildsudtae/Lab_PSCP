"""Safe"""
def main():
    """Safe"""
    password1 = input()
    password2 = input()
    count = 0
    lenpassword = len(password1)
    for i in range(lenpassword):
        x1 = abs((ord(password1[i])+26)-ord(password2[i]))
        x2 = abs(ord(password1[i])-ord(password2[i]))
        x3 = abs((ord(password2[i])+26)-ord(password1[i]))
        x4 = abs(ord(password2[i])-ord(password1[i]))
        x = min(x1,x2,x3,x4)
        count += x
    print(count)
main()
