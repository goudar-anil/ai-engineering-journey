def gradientDescent(learning_rate):
    w = 0
    target = 3

    print(f"\n learning rate: {learning_rate}")

    for step in range(10):
        error = w - target
        loss = error ** 2
        
        gradient = 2 * error

        w = w - learning_rate * gradient

        print(
            f"Step {step + 1}: "
            f"Value = {w:.4f}, "
            f"Loss = {loss:.4f}"
        )

gradientDescent(0.1)
gradientDescent(1.1)