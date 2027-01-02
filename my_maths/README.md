## Linear Algebra

    - It involves studing of Scalaros, Vectors, Matrices and their operations.
    - AI model usually convert information into numerical representations and perform
        mathematical operations.

    - Example:
        Text -> Numerical Vectors
        Images -> Numerical Matrices
        Audio -> Numerical represenations
        LLMs -> Embedding vectors and matrix operations.

#### Scalar

    - It is a simple numerical value
    - Ex: 5, 10, 0.1, 0.002
    - temperature, speed, learning_rate are represened using this scalar.
    - Mathematically, it would be x = 10

#### Vector

- It is an ordered collection of numerical values
- [0.2, 0.3, 0.6, 0.9]

Example:

$$
v = \begin{bmatrix} 10 \\ 20 \\ 30 \end{bmatrix}
$$

- the above vector contains 3 values and its dimension is 3.

  ```
  import numpy as np

  vector = np.array([10, 20, 30])

  print(vector)
  print(vector.shape) #3
  ```

### Why vectors matter in AI

Imagine representing a document using three numerical features:

| Feature             | Value |
| ------------------- | ----: |
| Technical content   |   0.8 |
| Business content    |   0.3 |
| Educational content |   0.9 |

Its vector representation is:

$$
D = [0.8,\ 0.3,\ 0.9]
$$

### Dot Product

Dot product is one of the most important operations in machine learning.

It determines how 2 vectros are strongly align with each other.

If positive → strong alignment

If negative → opposite alignment

If zer0 → no directional alignment

It helps calculate relationships between vectors and is widely used in:

- Neural networks.
- Attention mechanisms in transformers.
- Embedding similarity.
- Recommendation systems.

- Dot product → measures alignment and magnitude together.
- Cosine similarity → measures What is cosine similarity?

### Cosine similarity measures how similar two vectors are by measuring the angle between them.

In simple terms:

It tells us whether two vectors point in similar directions, regardless of their magnitudes.

For example, imagine two documents:

- Document A: "Machine learning and artificial intelligence."
- Document B: "AI models and deep learning."
  An embedding model converts both documents into numerical vectors.

Cosine similarity helps us measure how similar their vector directions are. similarity independent of magnitude.

If 1 → similar direction/max similarity

If -1 → oppistite direction/max opposite similarity

If 0 → no directional similarity
