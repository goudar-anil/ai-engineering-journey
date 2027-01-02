from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("all-MiniLM-L6-v2")

# sentence = input("Enter your question?\n")

# embedding = model.encode(sentence)

# print(f"Sentence embeddings is: {embedding}")

# print(f"type of embedding is: {type(embedding)}")
# print(f"shape is: {embedding.shape}")
# print(f"length is: {len(embedding)}")
# sentences = [
#     "I love programming",
#     "I enjoy software development",
#     "The weather is beautiful today"
# ]

# embeddings = model.encode(sentences)

# print(type(embeddings))
# print(embeddings.shape)


# similarity_matrix = util.cos_sim(embeddings, embeddings)

# print(similarity_matrix)


documents = [
    {"id": 1, "text": "I love programming"},
    {"id": 2, "text": "I enjoy software development"},
    {"id": 3, "text": "The weather is beautiful today"}
]

document_texts =  [doc["text"] for doc in documents]
document_embeddings = model.encode(document_texts)

query = "I like coding"
query_embedding = model.encode(query)

similarities = util.cos_sim(query_embedding, document_embeddings)