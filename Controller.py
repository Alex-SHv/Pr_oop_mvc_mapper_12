from Model import BookEntity
from Mapper import BookMapper
from View import BookView

class BookController:
    def __init__(self):
        self.books = [
            BookEntity(1, "1984", "George Orwell", 12.5, "ic-001"),
            BookEntity(2, "Brave New World", "Aldous Huxley", 10.0, "ic-002")
        ]
        self.mapper = BookMapper()
        self.view = BookView()

    def run(self):
        dtos = self.get_all_books()
        self.view.render_books(dtos)

    def get_all_books(self):
        return self.mapper.to_dto_list(self.books)

controller = BookController()
controller.run()