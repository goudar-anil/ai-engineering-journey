import numpy as np

x = np.array([3, 5, 7])
y = np.array([2, 4, 6])

print(f"Dot product: {np.dot(x, y)}")



def cosine_simialirty(a: list, b: list ) -> int:
    dot_product = np.dot(a, b)
    magnitude_a = np.linalg.norm(a)
    magnitude_b = np.linalg.norm(b)

    if magnitude_a == 0 or magnitude_b == 0:
        raise ValueError('Invalid vectors with zero magnitude')

    cos_sim = dot_product / (magnitude_a * magnitude_b)

    # print(f"dot product: {dot_product}")
    # print(f"magnitude of a: {magnitude_a}")
    # print(f"magnitude of b: {magnitude_b}")
    # print(f"cosine similarity: {cos_sim}")
    return cos_sim

a = [1, 0]
b = [1, 1]

simialarity = cosine_simialirty(a, b)