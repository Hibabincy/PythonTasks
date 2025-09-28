def gcd(g,c):
    while c:
        g,c=c,g%c
    return g
def lcm(g,c):
    return(g*c)//gcd(g,c)
g=int(input("first number: "))
c=int(input("seconf number: "))
print(f"GCD: {gcd(g,c)}\nLCM: {lcm(g,c)}")            