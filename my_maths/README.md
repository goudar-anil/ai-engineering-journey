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

Here are clean study notes for your **Machine Learning Model Evaluation** topic. You can save these for revision.

# **Machine Learning – Model Evaluation Notes**

## **1. Confusion Matrix**

**Definition:** A confusion matrix is a table used to evaluate a classification model by comparing its predicted results with the actual results.

It contains four outcomes:

| Term                | Definition                                              |
| ------------------- | ------------------------------------------------------- |
| True Positive (TP)  | Model predicts Positive, and actual result is Positive. |
| True Negative (TN)  | Model predicts Negative, and actual result is Negative. |
| False Positive (FP) | Model predicts Positive, but actual result is Negative. |
| False Negative (FN) | Model predicts Negative, but actual result is Positive. |

## **2. Accuracy**

**Definition:** Accuracy measures the percentage of total predictions that the model correctly classified.

Formula:

\\[ Accuracy = \frac{TP+TN}{TP+TN+FP+FN} \\]

Example: If 85 out of 100 predictions are correct, accuracy = 85%.

## **3. Precision**

**Definition:** Precision measures how many of the positive predictions made by the model were actually positive.

Formula:

\\[ Precision = \frac{TP}{TP+FP} \\]

Example: Model predicts 50 customers will purchase, and 40 actually purchase.

\\[ Precision = \frac{40}{50}=80\\% \\]

## **4. Recall**

**Definition:** Recall measures how many of the actual positive cases the model successfully identified.

Formula:

\\[ Recall = \frac{TP}{TP+FN} \\]

Example: Out of 100 customers who actually purchased, the model correctly identified 80.

\\[ Recall = \frac{80}{100}=80\\% \\]

## **5. F1-Score**

**Definition:** F1-score is the harmonic mean of precision and recall. It balances both metrics into one score.

Formula:

\\[ F1 = 2 \times \frac{Precision \times Recall}{Precision+Recall} \\]

Example:

Precision = 80%

Recall = 80%

\\[ F1 = 80\\% \\]

## **6. Quick revision table**

| Metric           | What does it measure?                     |
| ---------------- | ----------------------------------------- |
| Confusion Matrix | Correct and incorrect prediction counts   |
| Accuracy         | Overall prediction correctness            |
| Precision        | Reliability of positive predictions       |
| Recall           | Ability to identify actual positive cases |
| F1-Score         | Balance between precision and recall      |

## **7. When should we use each metric?**

| Metric    | Useful when                      |
| --------- | -------------------------------- |
| Accuracy  | Classes are reasonably balanced  |
| Precision | False positives are costly       |
| Recall    | False negatives are costly       |
| F1-Score  | Both precision and recall matter |

**Important example:**

- Spam detection: Precision can be important because we don't want genuine emails marked as spam.
- Disease detection: Recall can be important because we don't want to miss actual positive cases.

- ROC Curve: Shows the trade-off between True Positive Rate and False Positive Rate at different thresholds.
- AUC: Measures how well a classification model distinguishes between positive and negative classes.
- AUC close to 1: Excellent discrimination.
- AUC close to 0.5: Similar to random guessing.
