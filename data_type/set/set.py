''' set is unordered collection of unique elements  i.e no duplicates are allowed
    and also mutable
    defined using {}   or set() function

    set is tetragenous data type i.e it can store multiple data types but only immutable data types
'''
#creating set
s={1,2,3,4,5}
print(s)
print(type(s))

'''
s1 = set()  #empty set
s2 = ([1,2,3,4,5])  #set from list
s3=("hello")  #set from string\

'''
#adding elements to set
s = {1,2,3}
s.add(4)
print(s) # {1,2,3,4}

s.update([5,6,7]) #adding multiple elements
print(s) # {1,2,3,4,5,6,7}

#removing elements from set
s.remove(7) # if element not found it will raise error
print(s) # {1,2,3,4,5,6}

s.discard(6) # if element not found it will not raise error
print(s) # {1,2,3,4,5}

s.pop() # removes and returns an arbitrary element from the set
print(s) # {2,3,4,5}   # random element removed

s.clear() # removes all elements from the set
print(s) # set()

# set operations
s1 = {1,2,3,4}
s2 = {3,4,5,6}
print(s1.union(s2)) # {1,2,3,4,5,6}  union of two sets
print(s1.intersection(s2)) # {3,4}  intersection of two sets
print(s1.difference(s2)) # {1,2}  elements in s1 but not in s2  s1 - s2
print(s1.symmetric_difference(s2)) # {1,2,5,6} elements in either s1 or s2 but not in both