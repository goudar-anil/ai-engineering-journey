## 1. Prediction vs Actual

    - Prediction - it is the output from the model.
    - Actual - actual value from the training data.

## 2. Error

    Error = Actual - Prediction

## 3. Loss Function

    - It is a function that measures how far the model's predictions
    are from the actual values.

    - Basically loss function finds error.

    - squaredError = (Error)^2 = (Actual - Prediction)^2

    \[MSE = \frac{\text{Sum of squared errors}}{\text{Number of predictions}}\]

    \[MSE = \frac{\sum (Actual-Predicted)^2}{n}\]

    - The model has to minimize the MSE for the better prediction.

    - To minimize the MSE, we need to adjust m, and this adjusting of parameter is called learning

## 4. Gradient Descent

    - It is a method that helps ML model to reduce its prediction erros by adjusting parameters.

    - Basically to minimize the MSE.

    - Gradient tells how quickly the loss changes when we change the parameters.

## 5. Learning rate (α)

    - It is the rate at which the parameters are updated.

    - too high, parameters are updated by too high margin
        - ex:  0.9 from 0.1

    - too low, parameters are updated by too less margin
        - ex: 0.201 from 0.2

    - Too small: learning can be very slow.
    - Too large: training can become unstable.
    - Suitable learning rate: helps the model converge efficiently.
    - Learning rate controls how far to move.
