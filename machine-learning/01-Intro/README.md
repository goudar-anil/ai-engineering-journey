## Topic: Introduction to Machine Learning

### 1. What is Machine Learning?

It is a branch of AI, where machine learns patterns from the
given data and when it is given a new input, it predicts the
output from the learned pattern.

### 2. Example

We want to predict the cost of the interior project.

| Kitchen Area | Project Cost |
| ------------ | -----------: |
| 40 sq.ft.    |        60000 |
| 50 sq.ft.    |        75000 |
| 60 sq.ft.    |        85000 |
| 70 sq.ft.    |        95000 |
| 80 sq.ft.    |       105000 |

### 3. Features and Label

Feature (X): Kitchen area.

Label (Y): Project cost.

The feature is the input provided to the model.
The label is the output the model learns to predict.

### 4. What is Model?

    - A model is an algorithm that finds the mathematical
      relationship between Feature and Label.
    - It uses the relationship to predict the output for new input.

### 5. Linear Regression

    - It is a model that uses a linear equation.
    - Equation of a line

    Y = mX + c , where Y = Predicted Output,
                       X = Input
                       m = slope
                       c = bias/intercept

### 6. Slope

    - Slope tells how much output varies for a change in input.
    - m = change in Output / change in input.

### 7. Bias/Intercept

    - It is minimum output when input is 0.

### 8. Parameters

    m and c are parameters of the model.
