#gcd 3 numbers

def gcd(a,b,c):
    num=0
    gcd=0
    if a<b and a<c:
      num =a
    elif b<c  and b<c:
      num=c
    else:
      num=c
    for i in range(1,num+1):
      if a%i==0 and b%i==0 and c%i==0:
        gcd=i
    return gcd     
print(gcd(15,25,30))










