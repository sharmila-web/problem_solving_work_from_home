def prime(num):
    count=0
    for i in range(1,num+1):
        if num%i==0:
            count=count+1
    if count==2:
        print("Its a prime num")
    else:
        print("Its not a prime")

prime(1)
prime(2)
prime(0)
