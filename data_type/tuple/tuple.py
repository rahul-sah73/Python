# tuple is immutable and ordered collection of items
# tuple can store any data type and allow duplicate elements

# creating a tuple
my_tuple = (1, 2, 3, "hello", 4.5, True)
print(my_tuple)
'''

t = () empty tuple
t1 = (1,) single element tuple

tuple are defined using parentheses or without parentheses
examle:
fruits = ("apple", "banana", "cherry") or fruits = "apple", "banana", "cherry" ) --> with parentheses
tuple = 1 , 2 , 3  --> without parentheses


t = (1) --> wrong way to define single element tuple  as 1 is just an integer not a tuple


'''

# accessing elements
fruits = ("apple", "banana", "cherry")
print(fruits[0])  # apple
print(fruits[-1]) # cherry

# slicing
print(fruits[1:3]) # ('banana', 'cherry')
print(fruits[:2])  # ('apple', 'banana')
print(fruits[::-1]) # ('cherry', 'banana', 'apple')

t = (1, 2, 3)
# t[0] = 10  # This will raise an error because tuples are immutable
# but if a tuple contains a mutable element like a list, that element can be modified
"""
example:
t = (1, 2, [3, 4])  
t[2][0] = 10  # This is allowed
print(t)  # Output: (1, 2, [10, 4])

"""

# tuple methods
# count() and index() are the only two built-in methods for tuples
num = (1, 2, 3, 4, 5, 3, 6 , 3 ,3 )
print(num.index(3))  # 2 (first occurrence of 3)
print(num.count(3))  # 4 (number of occurrences of 3)
# tuples can be concatenated and repeated

#unpacking
fruits = ("apple", "banana", "cherry")
a, b, c = fruits
print(a)  # apple
print(b)  # banana
print(c)  # cherry
# if number of variables is less than number of elements in the tuple, we can use * to collect the remaining elements
fruits = ("apple", "banana", "cherry", "orange", "kiwi")
a, b, *c = fruits
print(a)  # apple   
print(b)  # banana                                 this is also known as unpacking wiht star operator
print(c)  # ['cherry', 'orange', 'kiwi']

#nested tuples
nested_tuple = (1, 2, (3, 4), (5, 6))
print(nested_tuple[2])  # (3, 4)
print(nested_tuple[2][0])  # 3

#packing
t = 1, 2, 3  # packing
print(t)  # (1, 2, 3)

