# list can store any data type  and list are mutable 
# list are ordered and allow duplicate elements

# creating a list
my_list = [1, 2, 3, "hello", 4.5, True]
print(my_list)

# accessing elements
fruits = ["apple", "banana", "cherry"]
print(fruits[0])  # apple
print(fruits[-1]) # cherry  

# slicing
print(fruits[1:3]) # ['banana', 'cherry']
print(fruits[:2])  # ['apple', 'banana']
print(fruits[::-1]) # ['cherry', 'banana', 'apple']

# adding elements
fruits.append("guwava")  # ad guwava to the end of the list
fruits.insert(1, "orange")  # insert orange at index 1
fruits.extend(["kiwi", "mango"])  # extend the list with multiple elements
print(fruits)  # ['apple', 'orange', 'banana', 'cherry', 'guwava', 'kiwi', 'mango']

# removing elements
fruits.remove("banana")  # remove banana
fruits.pop()   #remove and return the last element 
fruits.pop(1)  # remove and return element at index 1
print(fruits)  # ['apple', 'cherry', 'guwava', 'kiwi']

#searching elements
num = [1, 2, 3, 4, 5, 3, 6 , 3 ,3 ]
print(num.index(3))  # 2 (first occurrence of 3)
print(num.count(3))  # 4 (number of occurrences of 3)

#sorting and reversing
numbers = [5, 2, 9, 1, 5, 6]
numbers.sort()  # sort the list in ascending order
print(numbers)  # [1, 2, 5, 5, 6  , 9]
numbers.reverse()  # reverse the list
print(numbers)  # [9, 6, 5, 5, 2, 1]

print(sorted(numbers))  # [1, 2, 5, 5, 6, 9] (returns a new sorted list without modifying the original)


b = list(map(int, input("Enter multiple values: ").split()))

# .split() will split the input string into a list of substrings based on whitespace by default.
# example input : 1 2 3 4 5
# output : [1, 2, 3, 4, 5]

