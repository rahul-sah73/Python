
'''Step 1: What problem is this solving?
We want to find all the positions (indices) in the list where the value is 10 .
'''


lst = [10 , 20 , 10 , 30 , 10 , 40]

indices = [i for i, x in enumerate(lst) if x == 10] # enumerate gives index and value
print(indices)  # [0, 2, 4]

'''
enumerate solves this.
It gives you both index and value at the same time.
Example:
for
i, x in enumerate(lst):
print(i, x)

'''

'''
Let's break this:
• i for i, x in enumerate(lst) -+ loop through each index and value.  this only gives i  but x for x we need to give  i , x in enumerate(lst) 
= l0 --> only keep indices where the value equals 10 .
• i --> collect the index.
So it collects all indices where the value is 10 .

'''