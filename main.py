# Write a program to perform the following operations: 
# 1. Create a tuple with different datatypes 
# 2. Create another tuple of integers 
# 3. Create a new tuple by adding 9 to the previous tuple 
# 4. Count the occurrences of an element in the tuple
# 5. Perform slicing on the tuple

count = 0
a = ("hi", 1, 8,True)
b = (1, 29, 0, 173, 1)
# b[4] = 9
for i in b:
    if i==1:
        count=count+1
print(count)
print(b[1:4])