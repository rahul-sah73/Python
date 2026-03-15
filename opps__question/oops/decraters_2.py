# *args --> takes arugments as tuple 
'''
def f(*args):
    print(args)

f(1, 2, 3)   # (1, 2, 3)

'''

# **kwargs --> keyword arguments --> takes arguments as dictionary 
'''
def f(**kwargs):
    print(kwargs)

f(a=10, b=20)   # {'a': 10, 'b': 20}

'''
def greet(fx):
    def dec(*args, **kwargs):
        print("moshi mosh")
        print("orewa monkey d . luffy ")
        fx(*args , **kwargs)
    return dec

@greet   
def hellow():                    
    print("oii zooroo , luffyy ")      
@greet
def add(a,b):
    print(a+b)

# hellow()
add(1,2)

