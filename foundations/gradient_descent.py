class Solution:
    def get_minimizer(self, iterations: int, learning_rate: float, init: int) -> float:
        x = init

        # Use gradient descent to approach the minimum through        repeated updates
        for i in range(iterations):
            # Derivative of x^2 is 2*x
            gradient = 2 * x

            # Update x in the opposite direction of the gradient
            x = x - learning_rate * gradient

        # Return the final value rounded to 5 decimal places
        return round(x, 5)