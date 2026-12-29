# arr=[4,1,4,8,2,4,10,1]
# a=3
# b=7
# total=0
# i=0
# while i<len(arr):
#     if arr[i]>a and arr[i]<b:
#         total=total+arr[i]
#     i=i+1
# print(total)        






def sum_between(arr,a,b):
  total=0
  i=0
  while i<len(arr):
    if arr[i]>a and arr[i]<b:
        total=total+arr[i]
    i=i+1
  return total
arr=[4,1,4,8,2,4,10,1]
print(sum_between(arr,3,7))
