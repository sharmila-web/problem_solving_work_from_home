
def binary(arr,target):
    low=0
    high=len(arr)-1
    count=0
    while low<=high:
        mid=(low+high)//2
        count=count+1

        if arr[mid]==target:
            print("found")
            print("comparisons",count)
            return
        elif target<arr[mid]:
            high=mid-1
        else:
            low=mid+1
    
    print("comparisons",count)     
binary([10,20,30,40,50,60,70],50)      























