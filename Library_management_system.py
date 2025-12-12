#Book Class with Encapsulation

class Book:
    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.status = "Available" 
        
        # Private Attribute for Encapsulation (used double underscore __)
        self.__isbn = isbn 

    # Getter Method: Allows reading the private attribute
    def get_isbn(self):
        return self.__isbn

    # Setter Method: Allows changing the status (but not the ISBN)
    def set_status(self, new_status):
        self.status = new_status
        
    def show_book_details(self):
        # We use the getter method here to get the private isbn
        print(f"Title: {self.title} | Author: {self.author} | ISBN: {self.get_isbn()} | Status: {self.status}")


#Library Management System Class

class LibrarySystem:
    def __init__(self):
        #all book objects
        self.books = [] 


    def add_book(self, title, author, isbn):
        new_book = Book(title, author, isbn)
        self.books.append(new_book)
        print(f"\n[SYSTEM] Book added: '{title}'")

    def remove_book(self, isbn):
        for book in self.books:
            # We must use the getter method to check the private attribute!
            if book.get_isbn() == isbn:
                self.books.remove(book)
                print(f"[SYSTEM] Book with ISBN {isbn} removed.")
                return 
        print(f"[SYSTEM] Error: Book with ISBN {isbn} not found.")

    def search_book(self, query):
        found = False
        print(f"\n--- Search Results for '{query}' ---")
        for book in self.books:
            # Search by title OR author (case-insensitive)
            if query.lower() in book.title.lower() or query.lower() in book.author.lower():
                book.show_book_details()
                found = True
        if not found:
            print("No matching books found.")

    def issue_book(self, isbn):
        for book in self.books:
            if book.get_isbn() == isbn:
                if book.status == "Available":
                    # Use the Setter method to change the status
                    book.set_status("Issued")
                    print(f"[SYSTEM] SUCCESS: Book '{book.title}' issued.")
                    return
                else:
                    print(f"[SYSTEM] Error: Book '{book.title}' is already {book.status}.")
                    return
        print(f"[SYSTEM] Error: Book with ISBN {isbn} not found for issue.")

class Person:
    def __init__(self, name, email):
        self.name = name
        self.email = email

class Librarian(Person):
    def __init__(self, name, email, staff_ID, education, years_of_experience, start_date): 
        super().__init__(name, email)
        self.staff_ID = staff_ID
        self.resume = self.Librarian_resume(education, years_of_experience, start_date)
    
    def show_details(self):
        print(f"Staff details: \nID: {self.staff_ID} \nName: {self.name}\nEmail: {self.email} ")

    def show_resume(self):
        print(f"Resume: \neducation: {self.resume.education} \nYears of Experience: {self.resume.years_of_experience}\nStart date: {self.resume.start_date}")

    class Librarian_resume:
        def __init__(self, education, years_of_experience, start_date):
            self.education = education
            self.years_of_experience = years_of_experience
            self.start_date = start_date

class Member(Person):
    def __init__(self, name, email, member_id, type, expiry_date):
        super().__init__(name, email)
        self.member_id = member_id
        self.card = self.Membership_card(type, expiry_date)
    
    class Membership_card:
        def __init__(self, type, expiry_date):
            self.type = type
            self.expiry_date = expiry_date
            self.LINK_TO_RENEW_CARD = "www.renewcard.in"
            
    def show_details(self):
        print(f"Member details: \nname: {self.name} \nemail: {self.email} \nmember_id: {self.member_id}")
    
    def show_membership_card(self):
        print(f"Membership card details: \nType: {self.card.type} \nExpiry date: {self.card.expiry_date}")
            
# Demonstrating: 

#Initialize System and People
library = LibrarySystem()
librarian_1 = Librarian("Tanaya Pawar", "tana248@gmail.com", 101, "Masters in Library management", 10, "2015-01-01")
member_1 = Member("Shiv", "shiv123@gmail.com", 11, "Annual", "2028-11-30")

#Add Books
library.add_book("OOP in Python", "Guido van Rossum", "001")
library.add_book("The Catcher in the Rye", "J.D. Salinger", "002")
library.add_book("Data Structures", "Smith", "003")

#Search Book
library.search_book("Python")

#Issue Book
library.issue_book("001") # Issues the Python book

#Search again
library.search_book("Python")

#Remove Book 
library.remove_book("002")

#Final Catalog Check
library.search_book("") # Search for everything
