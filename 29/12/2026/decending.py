nums = [50,40,30,20,10]
target = 30
low = len(nums)-1
high = 0
while low>=high:
  mid = (low+high)//2
  if nums[mid]==target:
    print(mid)
    break
  elif nums[mid] > target:
   low = mid +1
  elif nums[mid] < target:
    high = mid-1

if  low< high:
    print("-1")

# def binary_search(nums,target):
#     low = len(nums)-1
#     high = 0
#     while low>=high:
#       mid = (low+high)//2
#       if nums[mid]==target:
#         return mid
#         break
#       elif nums[mid] > target:
#         low = mid +1
#       elif nums[mid] < target:
#         high = mid-1
# nums = [50,40,30,20,10]        
# print(binary_search(nums,50))
  