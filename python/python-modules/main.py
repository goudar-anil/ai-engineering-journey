from services.document_processor import calculate_total_pages
from services.document_processor import get_document_titles
from services.cost_calculator import calculate_total_cost
from services.embedding_service import generate_embedding
from services.document_processor import validate_document

documents = [
    {"title": "AI Basics", "pages": 10},
    {"title": "Python Guide", "pages": 20},
    {"title": "RAG Architecture", "pages": 30}
]

total_pages = calculate_total_pages(documents)
titles = get_document_titles(documents)
total_cost = calculate_total_cost(total_pages, 5)

print(f"Total Pages: {total_pages}")
print(f"Document Titles: {titles}")
print(f"Total Cost with 5 per page: {total_cost}")
print(f"Embedding: {generate_embedding("What is Retrieval Augmented Generation?")}")


def process_document(document, cost_per_page):
    try:
        if document["pages"] <= 0:
            raise ValueError
        print(document["title"], document["pages"])
        total_cost = document['pages'] * cost_per_page
    except ValueError:
        print("Value error")
    except KeyError:
        print('Key error')
    except TypeError:
        print('Type error')
    else:
        print("success cost: ", total_cost)
    finally:
        print('Document processing attempt completed')


document = {
    "title": "AI Basics",
    "pages": 100
}

process_document(document, 5)

document = {
    "title": "AI Basics"
}

process_document(document, 5)

document = {
    "title": "AI Basics",
    "pages": "hundred"
}

process_document(document, 5)


document = {"title": "AI Basics", "pages": 100, "format": "pdf"}
validate_document(document)

document = {"title": "AI Basics", "pages": 0, "format": "pdf"}
validate_document(document)

document = {"title": "AI Basics", "pages": 600, "format": "pdf"}
validate_document(document)

document = {"title": "AI Basics", "pages": 100, "format": "txt"}
validate_document(document)
