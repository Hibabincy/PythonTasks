def quad(a,b,c):
    d=b*b-4*a*c
    if d>0:
        r1=(-b+d**0.5)/(2*a)
        r2=(-b-d**0.5)/(2*a)
        print("Roots are:",r1,"and",r2)
    elif d==0:
        r=-b/(2*a)
        print("Root is:",r)
    else:
        real=-b/(2*a)
        imag=(abs(d)**0.5)/(2*a)
        print("Roots are:",str(real)+"+"+str(imag)+"i","and",str(real)+"-"+str(imag)+"i","\n")

a=float(input("\nEnter a:"))
b=float(input("Enter b:"))
c=float(input("Enter c:"))
quad(a,b,c)
