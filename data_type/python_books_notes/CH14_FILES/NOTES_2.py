# Catching Expression 

'''
1. if you try to open a file that doesn't exist , you get an IOError:

2 . If you don't have permission to to access a file , you get  permissionError 

3.if you try to open directory  for reading , you get 
>>> fin = open ('/home')
>>> IsADirectoryError


'''

# try syntax is similar to an if ....else statement 

try:
    fin = open('dont_exist_file')
except:
    print("this wont show error")

# handling  an exception with try statement is called  catching  an exception 


 

