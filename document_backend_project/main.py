from services import validate_document
from exceptions import (InvalidDocumentError, UnsupportedFormatError, DocumentTooLargeError)
from services import calculate_cost

documents = [
    {"title": "AI Basics", "pages": 100, "format": "pdf"},
    {"title": "Python Guide", "pages": 200, "format": "docx"},
    {"title": "ML Guide", "pages": 50, "format": "pdf"}
]

def process_documents(documents: list[dict]) -> list:
    all_docs_valid = True
    for doc in documents:
        try:
            validate_document(doc)
        except InvalidDocumentError as error:
            print(error)
            all_docs_valid = False
        except DocumentTooLargeError as error:
            print(error)
            all_docs_valid = False
        except UnsupportedFormatError as error:
            print(error)
            all_docs_valid = False

    if all_docs_valid is True:
        (individual_costs, total_cost, average_cost) = calculate_cost(documents)

        return {
            "status": "success",
            "document_count": len(documents),
            "cost_details": {
                "individual_costs": individual_costs,
                "total_cost": total_cost,
                "average_cost":average_cost
            }
        }
    else:
        return {
            "status": "failed",
            "message": "Invalid documents are present"
        }

print(process_documents(documents))