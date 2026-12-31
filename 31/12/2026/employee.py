# Given two arrays, emp_names and salary, where emp_names[i] represents the name of an employee and salary[i] represents their corresponding salary, find and print the name of the employee who earns the maximum salary.

# You can assume that both arrays have the same length.

# Sample Input 1:
# emp_names = ["Arun", "Priya", "Rahul", "Sneha"]
# salary = [25000, 45000, 30000, 50000]
# Sample Output 1:
# Sneha
# Explanation: Sneha earns the maximum salary of 50,000.

# ample Input 2:
# emp_names = ["Kiran", "Meena", "John", "Divya", "Sam"]
# salary = [60000, 85000, 75000, 90000, 50000]

# Sample Output 2:
# Divya
# Explanation: Divya earns the maximum salary of 90,000, which is the highest among all employees.

# Given an array containing the marks of students, print all the marks greater than or equal to 40.

# Input: [25, 65, 80, 35, 90, 40]

# Output: [65, 80, 90, 40]


def max_sal(salary,emp_names):
    a= salary[0]
    c=0
    for i in range(len(salary)):
        if salary[i]>a:
            a = salary[i]
            c=i
    return(emp_names[c])
z = ["Arun", "Priya", "Rahul", "Sneha"]
y = [25000, 45000, 30000, 50000]
print(max_sal(y,z))