class SocialMediaProfile:
    def __init__(self, username):
        self.username = username
        self.posts = []                  

    def add_post(self, content):
        self.posts.append(content)
        print(f"{self.username} dodał nowy post: {content}")

    def display_timeline(self):
        print(f"\n=== TIMELINE użytkownika: {self.username} ===")
        if self.posts:                   
            for numer, post in enumerate(self.posts, start=1):
                print(f"{numer}. {post}")
        else:
            print("Brak postów.")
        print("========================================\n")

profil = SocialMediaProfile("johndoe")

profil.add_post("Hello, world!")
profil.add_post("Had a great day at the park!")
profil.add_post("What's up, Natalie? How are you?")

profil.display_timeline()