def binary_search(arr, target):
    low = 0
    high = len(arr) - 1
    count = 0

    while low <= high:
        mid = (low + high) // 2
        count += 1

        if arr[mid] == target:
            print("Element found")
            print("Comparisons:", count)
            return

        elif target > arr[mid]:
            low = mid + 1

        else:
            high = mid - 1

    print("Element not found")
    print("Comparisons:", count)


binary_search([10, 20, 30, 40, 50, 60, 70], 50)