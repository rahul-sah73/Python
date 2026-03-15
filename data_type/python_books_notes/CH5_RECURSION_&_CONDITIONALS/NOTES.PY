# Floor Division --> // 
# --> divides two numbers and rounds doun to an integer   ex :  105 // 60  = 1   

# note : rounds off not to the closest int it removes number after  " . "

'''
Boolean Expression  --> an expression that is either true or false 

'''

#Recursion 
#--> it is legal for one function to call another ; it is also legal for a function to call it self 

def countdown(n):
    if n <= 0:
        print("You Are Dead , Boom is Blasted!")
    else:
        print(n)
        countdown(n-1)

countdown(10)

# def lodu(n):
#     print(f"{n} : hellow ")
#     lodu(n+1)

# lodu(1)