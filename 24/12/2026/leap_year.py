def leap_year(arr):
    for i in range(len(arr)):
        year = arr[i]

        if year % 400 == 0:
            print(year)

        elif year % 4 == 0 and year % 100 != 0:
            print(year)


leap_year([2000, 2004, 1900, 2023, 2024, 2028])