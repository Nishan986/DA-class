#1) Create a class Book create its attributes
class Book:
    def __init__(self, title, author, year):
        # Attributes
        self.title = title
        self.author = author
        self.year = year

    def display_info(self):
        print("Book Title:", self.title)
        print("Author:", self.author)
        print("Published Year:", self.year)

# Creating an object of the Book class
book1 = Book("Harry Potter", "J.K. Rowling", 1997)

# Calling the method
book1.display_info()



#2) Create a class Movies create its attributes

class Movie:
    def __init__(self, name, category, time):
        self.name = name
        self.category = category
        self.time = time
    

    def flim (self):
        print("Movie name:", self.name )
        print("Category:", self.category)
        print("Time:" , self.time)

m1= Movie("RAW","ACTION","2.30 HR")

m1.flim()