'''Write a library class with no_of_books and books as two instannce variable . write a program to create a library from this library class and show how you can print all books , add a book and get the number o books using different methods . show tha your program  doesn't persist  the books after the program is stooped ''' 

class library:
    def __init__(self):
        self.nobooks = 0
        self.books = []
    
    def addbooks(self,book):
        self.books.append(book)
        self.nobooks = len(self.books)

    def totalbooks(self):
        print(f"the library has {self.nobooks} books")
    def showbooks(self):
        for books in self.books:
            print(books)

l = library()
l.addbooks("re:zero vol 1")
l.addbooks("re:zero vol 2")
l.addbooks("re:zero vol 3")
l.totalbooks()
l.showbooks()


         