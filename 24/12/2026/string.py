def first(arr):
    small = arr[0]

    for i in range(1, len(arr)):
        word = arr[i]

        for j in range(len(word)):
            if j == len(small):
                small = word
                break

            if word[j] < small[j]:
                small = word
                break

            elif word[j] > small[j]:
                break

    print(small)


first(["banana", "apple", "cat", "ant","elephant"])