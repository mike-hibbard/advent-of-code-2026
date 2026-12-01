
"""
Part 1 - Recipe
1. Put the data into a list.
2. Gets all unique instances.
3. Use a counter function to count instances, and append to a new list.
4. Find the product of the first 3 items in the new list.

"""

# Test data
data = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""

# Actual data
data_file = open("dec-01/puzzle-input.txt", "r")
data = data_file.read()
data_file.close()

# 1. Put the data into a list.
indentifiers_list = data.splitlines()
#print(indentifiers_list)

# 2. Gets all unique instances.
unique_identifiers = set(indentifiers_list)
#print(unique_identifiers)

# 3. Use a counter function to count instances, and append to a new list.
identifiers_count = []
for ui in unique_identifiers:
    count_of_identifiers = (int(ui),indentifiers_list.count(ui))
    #print(f"{ui}: {count_of_identifiers}")
    identifiers_count.append(count_of_identifiers)

# Sort the list 
identifiers_count.sort(key=lambda i: (i[1], i[0]), reverse=True)
#print(identifiers_count)    

# 4. Find the product of the first 3 items in the new list.
answer1 = identifiers_count[0][0] * identifiers_count[1][0] * identifiers_count[2][0]
print(f"Part One:  {answer1}")

"""
Part 2 - Recipe
1. As above, just change the sort to be asc.

"""

# Sort the list, no reverse
identifiers_count.sort(key=lambda i: (i[1], i[0]))

answer2 = identifiers_count[0][0] * identifiers_count[1][0] * identifiers_count[2][0]
print(f"Part One:  {answer2}")