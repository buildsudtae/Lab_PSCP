import string
import time

text = "narak tee suddd <3"
temp = ""

for ch in text:
    for i in string.printable:
        if i == ch or ch == " ":
            time.sleep(0.03)
            temp += ch
            break
        else:
            time.sleep(0.03)
            print(temp + i)

print(temp)