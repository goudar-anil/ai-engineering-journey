from services import validate_document
from exceptions import (InvalidDocumentError, UnsupportedFormatError, DocumentTooLargeError)
from services import calculate_cost
from models.Document import Document

documents = [
    {"title": "AI Basics", "pages": 100, "format": "pdf"},
    {"title": "Python Guide", "pages": 200, "format": "docx"},
    {"title": "ML Guide", "pages": 50, "format": "pdf"}
]

documents = [
    {"title": "AI Guide", "pages": 100, "format": "pdf"},
    {"title": "", "pages": 200, "format": "docx"},
    {"title": "ML Guide", "pages": 50, "format": "pdf"}
]
from pydantic import ValidationError

def process_documents(documents: list[dict]) -> dict:
    document_models = []
    errors = []

    for index, doc in enumerate(documents):
        try:
            validated_document = Document.model_validate(doc)
            document_models.append(validated_document)

        except ValidationError as error:
            errors.append({
                "document_index": index,
                "details": error.errors()
            })

    if errors:
        return {
            "status": "failed",
            "errors": errors
        }

    cost_details = calculate_cost([document.model_dump() for document in document_models])

    return {
        "status": "success",
        "document_count": len(document_models),
        "cost_details": cost_details
    }

print(process_documents(documents))