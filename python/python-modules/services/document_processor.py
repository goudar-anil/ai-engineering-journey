'''
 {"title": "AI Basics", "pages": 10}
'''
# from exceptions.document_errors import InvalidDocumentError
# from exceptions.document_errors import DocumentTooLargeError
# from exceptions.document_errors import UnsupportedFormatError

def calculate_total_pages(documents: list[dict]) -> int:
    pages = list(map(lambda doc: doc["pages"], documents))
    total = sum(pages, 0)
    return total


def get_document_titles(documents: list[dict]) -> list[str]:
    return list(map(lambda doc: doc["title"], documents))


class InvalidDocumentError(Exception):
    pass

class DocumentTooLargeError(Exception):
    pass

class UnsupportedFormatError(Exception):
    pass


def validate_document(document: dict) -> bool:
    try:
        if document["pages"] <= 0:
            raise InvalidDocumentError("Page count is zero or negative")
        elif document["pages"] > 500:
            raise DocumentTooLargeError("Page count exceeds 500")
        elif document["format"] != "pdf" and document["format"] != "docx":
            raise UnsupportedFormatError("File format is not PDF or DOCX")
    except InvalidDocumentError as error:
        print("Invalid Document Error: ", error)
    except DocumentTooLargeError as error:
        print("DocumentTooLargeError: ", error)
    except UnsupportedFormatError as error:
        print("UnsupportedFormatError: ", error)
    except Exception:
        print("Error in validate document")
    else:
        print("Document validation is completed")