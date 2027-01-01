
from fastapi import FastAPI

from models.Document import DocumentProcessingRequestBody 

app = FastAPI(
    title = "AI Document Processing API",
    version = "1.0.0"
)

@app.get('/')
def health_check():
    return {
        "status": "healthy",
        "message": "AI Document Processing API is running"
    }


@app.post("/documents/process")
def process_documents_endpoint(request: DocumentProcessingRequestBody):
    return {
        "status": "Received",
        "document_count": len(request.documents)
    }