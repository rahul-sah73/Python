from functools import reduce  # to use reduce we have to import it 

num = [ 1 , 2 , 3, 4 , 5 , 6 ]
sum = reduce( lambda x , y : x + y , num)
print(sum)