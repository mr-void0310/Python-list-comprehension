# This is a simple example of using list comprehension to create a new list by multiplying each element in the original list by 2.
nums = [1, 2, 3, 4, 5 ]
result = [n for n in nums]
print(result)

# This is another example of using list comprehension to create a new list by adding 1 to each element in the original list.
nums = [1, 2, 3, 4, 5 ]
result = [n * 2 for n in nums]
print(result)

nums = [1, 2, 3, 4, 5 ]
result = [n for n in nums if n % 2 == 0]
print(result)

# This is an example of using list comprehension to create a new list by adding an exclamation mark to each word in the original list.
words = ["hello", "world", "python", "programming"]
result = [w + "!" for w in words]
print(result)