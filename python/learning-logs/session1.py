# from dataclasses import dataclass

# @dataclass
# class Document:
#     document_id: int
#     name: str
#     document_type: str
#     pages: int

# doc_keys = ['Document', 'Name', 'Type', 'Pages']

# docs = [
#     {
#         doc_keys[0]: 1,
#         doc_keys[1]: 'Kitchen_Estimate.pdf',
#         doc_keys[2]: 'Estimate',
#         doc_keys[3]: 12
#     },
#     {
#         doc_keys[0]: 2,
#         doc_keys[1]: 'Bedroom_Design.pdf',
#         doc_keys[2]: 'Design',
#         doc_keys[3]: 8
#     },
#     {
#         doc_keys[0]: 3,
#         doc_keys[1]: 'Electrical_Plan.pdf',
#         doc_keys[2]: 'Technical',
#         doc_keys[3]: 15
#     }
# ];

# def totalPages():
#     pages = 0
#     for doc in docs:
#         pages += doc[doc_keys[3]]
#     return pages

# def documentWithMorePages(minPages):
#     requiredDocs = []
#     for doc in docs:
#         if doc[doc_keys[3]] > minPages:
#             requiredDocs.append(doc[doc_keys[1]])
#     return requiredDocs

# def uniqueDocumentTypes():
#     docTypes = []
#     for doc in docs:
#         docTypes.append(doc[doc_keys[2]])
#     return docTypes

# def get_document_summary():
#     print(f"Total Documents: {len(docs)}\n")
#     print(f"Total pages: {totalPages()}\n")
#     print(f"\n\nDocuments above 10 pages:\n {documentWithMorePages(10)}\n")
#     print(f"Unique document types: \n {uniqueDocumentTypes()}")

# get_document_summary()

documents = [
    {"name": "Kitchen.pdf", "pages": 12},
    {"name": "Bedroom.pdf", "pages": 8},
    {"name": "Electrical.pdf", "pages": 15}
]

def calculate_total_pages(documents: list[dict]) -> int:
    pages = 0
    for doc in documents:
        pages += doc["pages"]
    return pages

print(calculate_total_pages(documents))



def calculate_total_cost(*args, **kwargs):
    costs = args
    project = kwargs.get('project_name', 'Kitchen project')
    discount = kwargs.get('discount', 100)
    total = 0
    for cost in costs:
        total += cost

    return {
        'Project': project,
        'Subtotal': total,
        'Final total': total - discount
    }

total = calculate_total_cost(
    1500,
    2500,
    3000,
    project_name="Kitchen Project",
    currency="INR",
    discount=500
)

print(total)


def analyze_document(pages: int, cost_per_page: float) -> dict:
    sub_total = pages * cost_per_page
    tax = sub_total * 0.18
    final_amount = sub_total + tax

    return {
        "total_pages": pages,
        "sub_total": sub_total,
        "tax": tax,
        "final_amount": final_amount
    }

result = analyze_document(100, 20)

print(result["total_pages"])
print(result["final_amount"])