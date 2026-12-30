def number(arr):
    max=arr[0]
    for i in range(len(arr)):
        if arr[i]>max:
            max=arr[i]
    count=0        
    for i in range(len(arr)):
        if max==arr[i]:
            count=count+1
    print(count)

number([1,2,3,4,3,2,4,4,4])     