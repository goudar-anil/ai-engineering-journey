## 1. Prediction vs. actual

- **Prediction:** The output produced by the model.
- **Actual:** The true value from the training data.

## 2. Error

$$
\text{Error} = \text{Actual} - \text{Prediction}
$$

## 3. Loss function

- A loss function measures how far the model's predictions are from the actual values.
- The squared error is the error multiplied by itself:

$$
\text{Squared error} = (\text{Error})^2
= (\text{Actual} - \text{Prediction})^2
$$

The mean squared error (MSE) is the average of the squared errors:

$$
\text{MSE}
= \frac{\text{sum of squared errors}}{\text{number of predictions}}
= \frac{\sum (\text{Actual} - \text{Prediction})^2}{n}
$$

- The model aims to minimize the MSE to make better predictions.
- To minimize the MSE, the model adjusts its parameters, such as \(m\). This
  adjustment is part of the learning process.

## 4. Gradient descent

- Gradient descent is a method that helps a machine-learning model reduce its
  prediction errors by adjusting its parameters.
- Its goal is to minimize the loss, such as the MSE.
- A gradient describes how quickly the loss changes as a parameter changes.

## 5. Learning rate (\(\alpha\))

- The learning rate controls how far the parameters move during each update.
- If it is too high, parameter updates may be too large. For example, a
  parameter might jump from \(0.1\) to \(0.9\).
- If it is too low, parameter updates may be very small. For example, a
  parameter might move from \(0.2\) to \(0.201\).
- A rate that is too small can make learning very slow.
- A rate that is too large can make training unstable.
- A suitable learning rate helps the model converge efficiently.

## Tokenization

- Tokenization breaks text into smaller units called **tokens** and maps them
  to numerical IDs.
- A model's tokenizer has a vocabulary: the set of tokens it recognizes.
- The tokenizer splits text into tokens and looks up each token's ID.

Example:

```text
Input:    "I love AI"
Tokens:   ["I", "love", "AI"]
Token IDs: [12, 45, 89]
```

## Embedding generation

- An embedding model maps token IDs to numerical vectors.
- It uses an embedding matrix, which stores a learned vector for each token.
- Rows correspond to token IDs, and columns correspond to vector dimensions.
- The embedding dimension is chosen as part of the model architecture.
- For a vocabulary of 4,000 tokens and an embedding dimension of 128, the
  embedding matrix has shape \(4000 \times 128\).
- The embedding matrix is typically initialized with random values. During
  training, optimization updates those values.

Optimization means finding parameter values that improve the model's
performance.

A basic training process is:

1. The model uses its current parameters to perform a task.
2. A loss function measures how well it performed.
3. Gradients indicate how the parameters affect the loss.
4. The parameters are updated.
5. The process repeats with more training examples.

## Loss

- Loss is a numerical value that measures how poorly the model performs its
  training objective.
- **Parameters** are values the model can learn.
- **Loss** measures the model's performance.
- **Training** improves the model by adjusting its parameters.
- A high loss indicates that the model is performing poorly, so its parameters
  need to be adjusted.
- Gradients describe how the loss changes when a parameter changes.
- The gradient is the derivative of the loss with respect to the parameters.
- The gradient gives the direction and rate of the loss's steepest increase.
- If a parameter's gradient is negative, increasing that parameter slightly
  will locally reduce the loss.

## Gradient descent update

Gradient descent updates a weight by moving in the direction opposite to its
gradient:

$$
w_{\text{new}}
= w_{\text{old}} - \alpha \frac{\partial L}{\partial w}
$$

Here, \(L\) is the loss, \(w\) is a weight, and \(\\alpha\) is the learning
rate.

## Backpropagation

    - It is process of calculating gradient for each paramter of the model.
    - Backpropagation calculates gradients; the optimizer uses those gradients to update the embedding values.

    - Everything from input token IDs through embedding lookup, weight operations and loss calculation is the forward pass.

    Embedding lookup → Forward pass → Loss → Backpropagation → Gradient calculation → Parameter updates.

## Gradient Accumulation

    - suppose a token is repeated, we have the same embeddings
    - the embeddings will be same and the gradient is calculated for each repeatation is accumulated into one

## Batch

    - During training, all training data set cannot be passed at once.
    - Ex: 1000 training dataset, divided into Batches of size 100, so 10 batches.
    - we use batch gradient during backpropagation

## Epoch

    - It means the model has processed the entire training dataset once.
    - For above exmaple, it will be 10 batches are required for a epoch.
    - We can have more epochs while training.


    Suppose:

    - Training examples = 600
    - Batch size = 100
    - Epochs = 3

    -> Total batches = 6
    -> to complete all trainings we need to run batches that completes one epoch, 6 batches per epoch
    -> we have 3 epochs, and an each epoch we have 6 updates and for 3, it is 18


    One important distinction to remember:

    - Batch: A group of training examples.
    - Epoch: One complete pass through the training dataset.
    - Optimizer update: One adjustment of model parameters using calculated gradients.

## Training Objective

    A training objective defines what the model should learn from the training data.
