'''
mutable and unordered collection of key:value pairs
defined using {} or dict() function 
keys must be unique and immutable (string, number, tuple)
values can be of any data type and can be duplicate

'''

#creating dictionary
d = {'name':'John', 'age':25, 'city':'New York'}
print(d)
print(type(d))
 
"""
d1 = {}  # empty dictionary
`d2 = dict()  # empty dictionary
d3 = dict(name='John', age=25, city='New York')  # using dict() function

"""

#accessing elements
d = {'name':'John', 'age':25, 'city':'New York'}
print(d['name'])  # John
print(d.get('age'))  # 25  # print(d.get('name'))  # John
print(d.get('country', 'USA'))  # USA (default value if key not found)  

#adding elements
d['country'] = 'USA'
print(d)  # {'name': 'John', 'age': 25, 'city': 'New York', 'country': 'USA'}

#updating elements
d['age'] = 26
print(d)  # {'name': 'John', 'age': 26, 'city': 'New York', 'country': 'USA'}
d.update({'city': 'Los Angeles', 'profession': 'Engineer'})
print(d)  # {'name': 'John', 'age': 26, 'city': 'Los Angeles', 'country': 'USA', 'profession': 'Engineer'}

#removing elements
d.pop('profession')  # removes key 'profession'
print(d)  # {'name': 'John', 'age': 26, 'city': 'Los Angeles', 'country': 'USA'}

d.popitem()  # removes and returns an arbitrary (key, value) pair
print(d)  # {'name': 'John', 'age': 26, 'city': 'Los Angeles'}

del d['age']  # removes key 'age'
print(d)  # {'name': 'John', 'city': 'Los Angeles'}   # difference between pop and del is pop returns the value of the removed key

d.clear()  # removes all elements
print(d)  # {}

#iterating through dictionary
d = {'name':'John', 'age':25, 'city':'New York'}
for key in d:
    print(key)  # name age city   iterates through keys

for value in d.values():
    print(value)  # John 25 New York   iterates through values

for key, value in d.items():
    print(key, value)  # name John  age 25  city New York   iterates through key-value pairs


#dictionary comprehension
squares = {x: x*x for x in range(5)}
print(squares)  # {0: 0, 1: 1, 2: 4, 3: 9, 4: 16}


#nested dictionary
students = { 
      
    'student1': {'name': 'John', 'age': 20},
    'student2': {'name': 'Jane', 'age': 22}

}
