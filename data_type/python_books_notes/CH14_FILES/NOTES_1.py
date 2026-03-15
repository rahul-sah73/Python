# Transient  data - data that is not stored in a file or database
#            run for a short time and produce some output , but when the program ends , their 
#            data desappears. if you run the program again , it start with a clean state


# Persistent data - data that is stored in a file or database
#            they run for a long time (or all the time ); they kee their at least some of their 
#            data in permanent storage ; and if they shut down and restart , they can pick up where
#            they left off


# read and write files 
# open() function - opens a file and returns a file object
#                   takes two arguments : the file name and a mode
#                   mode can be 'r' for read (default) , 'w' for write , 'a' for append , 'b' for binary
#                   'r+' for read and write
#                   if the file does not exist , 'r' and 'r+' will raise an error
#                   'w' will create a new file or overwrite an existing file

fout = open('output.txt ','w') # open file for writing
line1 = "This is the first line\n"
fout.write(line1)

line2 = "This is the second line\n"
fout.write(line2)

x = 42
fout.write("The answer is " + str(x) + "\n") # convert x to string before 

fout.write(" i have spoted %d monkeys in my clz " % x)

fout.close() # close the file
# always close the file when done to free up system resources


'''
FORMAT OPERATER 
--> The argument of write has to be a string , so if you want to write a number , you have to convert it to a string first

---> Another way to format a string is to use the format operator %
x = 10 
'%d' % x    . '10' -> result is a string , so donot confuse with integer value 

'''
#  if there are more than one value to format , you can pass a tuple of values 
#  "in %d yers i have read about %f books average  in weaks related to %s" % (3 , 4.5 , 'python')

#files name and paths 
'''
--->files are organised in directories(also called folders)

os.gwtcwd()  #  returns the name of the current directory 
cwd --> stands for current working directory

a string like 'CH14_FILES/NOTES.py' that identifies  FILE OR DIRECTORY is called a path

a simple file name like memo.txt is also called a path , but it is a relative path
because it relates  to the current working directory

A path that begins with /  does not relate to the current working directory
it is called an absolute path because it relates to the root directory
'''
import os 
cwd = os.getcwd()
print(cwd)

print(os.path.abspath('anime_list.txt')) # returns the absolute path of the file

print(os.path.abspath('.')) # returns the absolute path of the current directory
