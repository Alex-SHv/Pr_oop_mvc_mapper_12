from Model import BookEntity
from DTO import BookDTO

class BookMapper:
    def to_dto(self, entity):
        dto = BookDTO(entity.id, entity.title, entity.author)
        return dto

    def to_dto_list(self, entities):
        result = []
        for entity in entities:
            dto = self.to_dto(entity)
            result.append(dto)
        return result