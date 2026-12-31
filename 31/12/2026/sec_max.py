def sec_max(arr):
    first = float("-inf")
    sec = float("-inf")
    for i in range(len(arr)):
        if first < arr[i]:
            sec = first
            first = arr[i]
        elif sec < arr[i] and first != arr[i]:
            sec = arr[i]
    return sec

print(sec_max([10, 50, 20, 40, 90, 60]))  
     