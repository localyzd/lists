# Write a Python program that does the following:
    # Creates an empty list called my_list.
    # Prompts the user to enter 5 integers, one at a time, and appends them to my_list.
    # Prints the sum of all the integers in my_list to the user.
    # Prints the largest and smallest integers in my_list to the user using the max() and min() functions, respectively.

# Have the function return a list containing the three answers and then print
# them separately

def myList():
    my_list = []
    my_list.append(int(input("first number: ")))
    my_list.append(int(input("second number: ")))
    my_list.append(int(input("third number: ")))
    my_list.append(int(input("fourth number: ")))
    my_list.append(int(input("fifth number: ")))
    sum = 0
    for num in my_list:
        sum += num
    return [sum, max(my_list), min(my_list)]
answers = myList()
print(f"sum: {answers[0]}")
print(f"max: {answers[1]}")
print(f"min: {answers[2]}")