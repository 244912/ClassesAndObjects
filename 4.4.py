class EBook:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages
        self.current_page = 1
        self.is_open = False

    def open(self):
        self.is_open = True

    def close(self):
        self.is_open = False

    def next_page(self):
        if self.is_open and self.current_page < self.pages:
            self.current_page += 1

    def prev_page(self):
        if self.is_open and self.current_page > 1:
            self.current_page -= 1

    def status(self):
        print(f"Książka: {self.title}")
        print(f"Autor: {self.author}")
        print(f"Strony: {self.current_page}/{self.pages}")
        print(f"Stan: {'otwarta' if self.is_open else 'zamknięta'}")