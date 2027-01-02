from linear_algebra import cosine_simialirty
import numpy as np

# vector database containing embeddings
documents = [
    {"text": "Document A", "embedding": [1, 0, 0]},
    {"text": "Document B", "embedding": [0, 1, 0]},
    {"text": "Document C", "embedding": [0.8, 0.6, 0]}
]

user_qn = input("Enter your question?")
# Hardcoded embedding, but this will be converted based on existing token/vocabulary
user_qn_embedding = np.array([1, 0, 0])


def get_similar_ranked_results(query_embedding, documents, top_k = 2) -> list[dict]:
    if top_k <= 0:
        raise ValueError('3rd argument should be valid int')
    similarity_results = []
    for document in documents:
        sim = cosine_simialirty(query_embedding, np.array(document["embedding"]))
        similarity_results.append({
            "text": document["text"],
            "similarity": sim
        })

    ranked = sorted(similarity_results, key=lambda item: item["similarity"], reverse=True)

    return ranked[:top_k]


print(get_similar_ranked_results(user_qn_embedding, documents, 1))

print(get_similar_ranked_results(user_qn_embedding, documents, 2))

print(get_similar_ranked_results(user_qn_embedding, documents, 5))