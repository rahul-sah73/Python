# rotate the elements of list by n positions 

def rotate_list(lst, n):
    return lst[-n:] + lst[:-n]  # slicing the list to rotate

lst = [1, 2, 3, 4, 5]
rotated_list = rotate_list(lst, 2)
print(rotated_list)  # Output: [4, 5, 1, 2, 3]