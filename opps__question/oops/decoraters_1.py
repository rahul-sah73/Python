#Decorators are a Python feature used to modify or enhance a function or class without changing its code.
def greet(fx):
    def dec():
        print("moshi mosh")
        print("orewa monkey d . luffy ")
        fx()
    return dec

@greet   # decoarter 
def hellow():                    
    print("oii zooroo , luffyy ")      
hellow()

# abouve syntax or below one
# greet(hellow)()