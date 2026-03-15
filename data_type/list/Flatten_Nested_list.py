''' Step 1: What does flatten mean?
 • To flatten means to take a nested structure (like a list containing lists inside lists) and turn it into a one-
 level list with no nesting.
 • Example:
 Input --> [1, [2, [3, 4], 5], 6]
Flattened --> [1, 2, 3, 4, 5, 6] '''

from collections.abc import Iterable

def flatten(list):
    for item in list:
        if isinstance(item, Iterable) and not isinstance(item, str):  # check if item is iterable and not a string  isinstace checks if the item is of a certain type
            yield from flatten(item)   # recursively call flatten on the item like if item is a list, it will call flatten on that list  just  like recursion
        else:
            yield item  # yield is like return but it returns a generator object which can be iterated over

nested_list = [1, [2, [3, 4], 5], 6]
flat_list = list(flatten(nested_list))
print(flat_list)  # Output: [1, 2, 3, 4, 5, 6]