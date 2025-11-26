from DTO import BookDTO

class BookView:
    def render_books(self, dtos):
        print("📚 Book list:")
        index = 1

        for dto in dtos:
            print(str(index) + ". " + dto.title + " — " + dto.author)
            index = index + 1