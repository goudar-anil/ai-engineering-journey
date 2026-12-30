# lambda functions

# a lambda function is an anonymous function
# lambda arguments: expression

# lambda functions prevents defining of function and can be used inline


'''
 Write a lambda function to square a number
'''
squared_number = lambda number : number ** 2

print(f"square of 10 is : {squared_number(10)}")
print(f"square of 20 is : {squared_number(20)}")
print(f"square of 15 is : {squared_number(15)}")


'''
 Write an Higher order function using lambda function
 An higher order function is a function that accepts a function as 
 parameter or returns a function
'''

def perform_operation(number, operation):
    return operation(number)

print(f"Perform square of number: {perform_operation(10, lambda number: number **2)}")
print(f"Perform cube of number: {perform_operation(10, lambda number: number **3)}")


'''
Write a map() expression that extracts all page counts.
'''
documents = [
    {"title": "AI Basics", "pages": 10},
    {"title": "Python Guide", "pages": 20},
    {"title": "RAG Architecture", "pages": 30},
    {"title": "LLM Engineering", "pages": 40}
]
pages = list(map(lambda document: document.get("pages"), documents))
print(pages)

pages_cost = list(map(lambda document: document.get("pages") * 5, documents))
print(f"page costs: {pages_cost}")


def calculate_document_costs(documents, cost_per_page):
    return list(map(lambda document: document.get("pages") * cost_per_page, documents))


costs = calculate_document_costs(documents, 5)
print(costs)


'''
Use filter() and lambda to select documents containing at least 30 pages.
'''
documents = [
    {"title": "AI Basics", "pages": 10},
    {"title": "Python Guide", "pages": 20},
    {"title": "RAG Architecture", "pages": 50},
    {"title": "LLM Engineering", "pages": 80},
    {"title": "Vector Database", "pages": 35}
]

def filter_large_documents(documents: list[dict], min_pages: int):
    docs = (filter(lambda document: document["pages"] >= min_pages, documents))
    required_docs = list(map(lambda doc: doc["title"], docs))
    return required_docs

print(filter_large_documents(documents, 30))

'''
Sort documents by page count from highest to lowest using sorted() and lambda.
'''
def sort_documents(documents: list[dict], descending: bool = True):
    sortedlist = sorted(documents, key= lambda doc: doc["pages"], reverse=descending)
    return list(map(lambda doc: doc["title"], sortedlist))

print(sort_documents(documents))