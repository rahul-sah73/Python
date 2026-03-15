## DATABASE --> is a file that organised for storing data . many data base are organised in same way as dictionary in the sense that they map from keys to value 

# module dbm provides an interference for creating and updating database files .

import dbm 
db = dbm.open('caption','c')  # c means database should be created 

db['cleese.png'] ='photo of jhon cleese'

print(db['cleese.png']) # output ;  b'photo of jhon cleese.'  the result is a byte object ,thats why it begans with b 

for key in db:
    print(key , db[key])

db.close()  # A limitation of dbm is that the key and values have to be string or bytes 

#pickling 
'''
>>>  A limitation of dbm is that the key and values have to be string or bytes . YOU WIL GET  erroe if you use another type 
     pickle module can help . it translet almost any type of object into a string  suitable for storage in database and then 
     translate strings back into objects 
     
'''

import pickle
t = [ 1 , 2 , 3 ] 

print(pickle.dumps(t))
