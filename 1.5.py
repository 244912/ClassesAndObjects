
class Book:
    def __init__(self, title, author, pages, price=48):  
        self.title = title
        self.author = author
        self.pages = pages
        self.price = price              
        self.current_page = 1
        self.is_open = False

    def open(self):
        self.is_open = True

    def close(self):
        self.is_open = False

    def change_page(self, page):
        self.current_page = page

    def display_info(self):
        print(f"Moja ulubiona książka to {self.title}.")
        print(f"Napisana przez {self.author}.")
        print(f"Książka ma {self.pages} stron.")
        print(f"Cena książki: {self.price} zł")         
        if self.is_open:
            print(f"Aktualnie czytam, strona {self.current_page}.")
        else:
            print("Będę czytać później.")

def main():

    favourite_book = Book(
        "Harry Potter and the Philosopher's Stone",
        "J. K. Rowling",
        223,
        48                                          
    )


    favourite_book.open()
    favourite_book.change_page(15)
    favourite_book.display_info()

    favourite_book.close()
    favourite_book.display_info()   

if __name__ == "__main__":
    main()