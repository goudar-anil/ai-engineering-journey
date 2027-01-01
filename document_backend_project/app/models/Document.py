from pydantic import BaseModel, Field, field_validator, ConfigDict

class Document(BaseModel):
    model_config = ConfigDict(extra='forbid')

    title: str = Field(min_length=1)
    pages: int = Field(gt=0)
    format: str

    @field_validator('title')
    @classmethod
    def validate_title(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("title cannot be empty")
        return value.strip()

    @field_validator('pages')
    @classmethod
    def validate_pages(cls, value: int) -> int:
        if value <= 0:
            raise ValueError('Pages cannot be negative')
        elif value > 500:
            raise ValueError("Pages cannot be more than 500")
        return value

    @field_validator('format')
    @classmethod
    def validate_format(cls, value: str) -> str:
        if value.strip().lower() not in ['pdf', 'docx']:
            raise ValueError('Invalid document format')
        return value.strip().lower()


class DocumentProcessingRequestBody(BaseModel):
    documents: list[Document] = Field(min_length=1)