# Input list as a string
input_str = "15 36 1 20 3 13"

# Step 1: Split the input string by spaces to get individual number strings
number_str_list = input_str.split()

# Step 2: Convert the list of number strings to a list of integers
number_list = list(map(int, number_str_list))

# Step 3: Sort the list of integers in descending order
sorted_list = sorted(number_list, reverse=True)

# Step 4: Print the sorted list
print(" ".join(map(str, sorted_list)))
