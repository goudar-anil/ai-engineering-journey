from exceptions import (InvalidDocumentError, DocumentTooLargeError, UnsupportedFormatError)

required_fields = ("title", "pages", "format")

def validate_document(document: dict) -> bool:
    # check all required keys are present in document
    for key in required_fields:
        if key not in document:
            raise InvalidDocumentError(f"Missing required field: {key}")

    title = document['title']
    pages = document['pages']
    doc_format = document['format']
    if not isinstance(pages, int) or isinstance(pages, bool) or not isinstance(title, str) or not isinstance(doc_format, str):
        raise InvalidDocumentError('Invalid values for document')
    elif len(title.strip()) == 0:
        raise InvalidDocumentError('Invalid title')
    elif pages <= 0:
        raise InvalidDocumentError('Document pages are invalid')
    elif pages > 500:
        raise DocumentTooLargeError('Invalid number of pages for document')
    elif doc_format.lower() not in ['pdf', 'docx']:
        raise UnsupportedFormatError('Invalid document type')
    else:
        return True