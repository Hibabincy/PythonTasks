def armstrong(n):
    num=str(n)
    nul=len(num)
    arm_sum=sum(int(digit)**nul for digit in num)
    return n==arm_sum
n=int(input("enter a number:"))
if armstrong(n):
    print("it is armstrong")
else :
    print("not an armstrong number")       