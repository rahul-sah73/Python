x = int(input("enter a number : "))
match x :
    case 0:
        print("case 0 ")
    case 1 :
        print("case  1")
    case 5:
        print("case 5 ")      # no need to use break statement 
    case 6 :
        print("case 6 ")
    case _:
        print("default case")