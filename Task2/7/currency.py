def calcdenom(amount):
    notes=[2000,500,100,50,20,10,5,2,1]
    for n in notes:
        num=amount//n
        if num>0:
            print(n,"x",num)
            amount=amount%n

amt=int(input("Enter amount: "))
calcdenom(amt)
