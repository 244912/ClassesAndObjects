# Klasa zarządzająca zbiorem kontaktów
class Contact_List:
    def __init__(self):
        self.contacts = []

    def add_new_contact(self, contact):
        self.contacts.append(contact)

    def display_contact_list(self):
        print("--- Contact List ---")
        for contact in self.contacts:
            # Wyświetlanie w jednej linii z odstępami
            print(f"{contact.name:15} {contact.email:20} {contact.telephone}")