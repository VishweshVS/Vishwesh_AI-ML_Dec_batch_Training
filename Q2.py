"""
Student Marks Analysis
A teacher stores the marks of five students in a Python list. The same marks must also be represented as a tuple for comparison. Tasks:
Create a list containing five student marks and convert it into a tuple.
Display both collections and their data types.
Find and display the highest and lowest marks using appropriate built-in operations.
Count how many students scored at least 40 marks.
Check whether all marks are within the valid range of 0 to 100 and display the Boolean result.
Try changing one element in the list and one element in the tuple. Observe the difference in behaviour. Explain your observation in a comment.
"""

sample= [78, 35, 92, 40, 61]

sample2=tuple(sample)
#Create a list containing five student marks and convert it into a tuple.

print(f"List: {sample}, Type: {type(sample)}")


#Display both collections and their data types.

print(f"Tuple: {sample2}, Type: {type(sample2)}")


#Find and display the highest and lowest marks using appropriate built-in operations.

print(f"Highest Marks: {max(sample)}, Lowest Marks: {min(sample)}")

#Count how many students scored at least 40 marks.
count=0
for mark in sample:
    if mark >= 40:
        count += 1
print(f"Number of students who scored at least 40 marks: {count}")

#Check whether all marks are within the valid range of 0 to 100 and display the Boolean result.
all_valid = all(0 <= mark <= 100 for mark in sample)
print(f"All marks are valid (0-100): {all_valid}")

#Try changing one element in the list and one element in the tuple. Observe the difference in behaviour. Explain your observation in a comment.
sample[0] = 80  # This will work because lists are mutable
# sample2[0] = 80  # This will raise a TypeError because tuples are immutable
print(f"Modified List: {sample}")
print(f"Tuple remains unchanged: {sample2}")