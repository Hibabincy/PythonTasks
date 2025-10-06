class Book:
    def __init__(self,title):
        self.title=title
        self.available=True
class Member:
    def __init__(self,name):
        self.name=name
        self.borrowedbooks=[]
class Library:
    def __init__(self):
        self.books=[]
    def addbook(self,book):
        self.books.append(book)
    def borrowbook(self,member,title):
        for book in self.books:
            if book.title==title and book.available:
                book.available=False
                member.borrowedbooks.append(book)
                print(member.name,"borrowed",title)
                return
        raise Exception("Book not available!")
    def returnbook(self,member,title):
        for book in member.borrowedbooks:
            if book.title==title:
                book.available=True
                member.borrowedbooks.remove(book)
                print(member.name,"returned",title)
                return
        raise Exception("Book was not borrowed!")
    def showavailable(self):
        print("\nAvailable books:")
        for book in self.books:
            if book.available:
                print(book.title)

lib=Library()
b1=Book("Macbeth")
b2=Book("AI")
lib.addbook(b1)
lib.addbook(b2)
s=Member("Hiba")
lib.showavailable()
lib.borrowbook(s,"Macbeth")
lib.showavailable()
lib.returnbook(s,"Macbeth")
lib.showavailable()
