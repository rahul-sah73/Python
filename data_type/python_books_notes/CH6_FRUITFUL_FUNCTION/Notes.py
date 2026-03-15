#return Value 
# --> We have seen return statement before , but in a fruitful Function THe return Statement includes an expression . 
#     this statement means : "Return immediately From this Function and use the following expression as a return value . "

# INCREMENTAL DEVELOPMENT 
# ---> To deal with increasing complex program , you might want to try a process called increament development 
#      The goal of increament development is to avoid long debugging session by adding and testing only a smalll amount of code at a time 


def is_divisible(x , y):
    if x % y == 0 :
        return "Yes"
    else :
        return "NO"
    
print(is_divisible(4 , 6))

'''
This chapter is not of that much but only holds some the contents of other topics like 
1.Return Values 
2.Incremental Devlopment 
3.Composition 
4.Boolen Function  
5.More on Recursion 
6.Leap of Faith   --> we asume that works properly like math.sin() math.exp()

'''

#  isinstance(n , int )  --> check if n is int or not 

# checking type 

def factorial(n):
    if not isinstance(n , int):
        print("Factorial is only for integers ")
        return None
    elif n < 0:
        print("Factorial is not defined for negative numbers ")
        return None
    elif n == 0 :
        return 1
    else:
        return n * factorial(n - 1)
    

def fact(n):
    space = " " * (4 * n)
    print(space , "factorial " , n)
    if n == 0:
        print(space , 'returning 1')
        return 1
    else :
        recurse = fact(n-1)
        result = n * recurse 
        print(space , 'returning ' , result)

        return result
    
fact(4)