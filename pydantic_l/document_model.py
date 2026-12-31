from pydantic import BaseModel, Field, field_validator

class Document(BaseModel):
    title: str = Field(min_length=1)
    pages: int = Field(gt=0)
    format: str

    @field_validator('title')
    @classmethod
    def validate_title(cls, value: str) -> str:
        if not value.strip():
            raise ValueError("Title cannot be empty")
        return value.strip()

    @field_validator("format")
    @classmethod
    def validate_format(cls, value: str) -> str:
        value = value.lower().strip()
        if value not in ("pdf", "docx"):
            raise ValueError("Only PDF and DOCX formats are supported")
        return value


try:
    valid_doc = Document(title= "hello", pages=100, format='pdf')
except ValueError as error:
    print(error)
