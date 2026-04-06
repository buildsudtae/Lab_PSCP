"""Parallelogram"""
def main():
    """Parallelogram"""
    txt = input()
    len_txt = len(txt)
    for i in range(1,len_txt+1):#ลูปครึ่งบน
        print(" "*(len_txt-i)+txt[:i])
    for i in range(1,len_txt):#ลูปครึ่งล่าง
        print(txt[i:])
main()
