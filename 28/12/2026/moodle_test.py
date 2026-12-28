# a = ["M 3","J 1","T 2"]
# sum = 0

# for i in range(len(a)):
#     b=a[i]
#     x=b[0]
#     quantity=int(b[2:])
#     if x=='M':
#         res = 500
#     elif x=='J':
#             res = 3000
#     elif x=='T':
#             res = 1500     
#     elif x=='P':
#             res = 10
#     sum = sum + (res*quantity)
# print(sum)  



def mug(a):
  t = 0

  for i in range(len(a)):
    b=a[i]
    x=b[0]
    quantity=int(b[2:])
    if x=='M':
            res = 500
            
    elif x=='J':
            res = 3000
    elif x=='T':
            res = 1500     
    elif x=='P':
            res = 10
    t = t + (res*quantity)
  print(t)
mug(["M 3","J 1","T 2"])
  