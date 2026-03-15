matrix = [[1,2,3],
          [4,5,6,],
          [7,8,9]]

transposed = list(map(list, zip(*matrix)))  # zip(*matrix) unpacks the rows and zips them into columns, map(list, ...) converts tuples to lists
print(transposed)   # [[1, 4, 7], [2, 5, 8], [3, 6, 9]]  

#  transpose a matrix like list  ( switch rows and columns)

