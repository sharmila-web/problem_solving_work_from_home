def bill(usage):
    total=0
    i=0
    while i<len(usage):
        units=usage[i]
        if units <=100:
            bill=units*8
        elif units <=300:
            bill=800+(units-100)*12
        else: 
                    bill=800+2400+(units-300)*15
        total=total+bill
        i=i+1
    return total 
usage=[350,150,100]
print(bill(usage))                      


