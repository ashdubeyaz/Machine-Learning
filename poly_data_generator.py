import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Generate 500 data points between -5 and 5
np.random.seed(42)
x = np.linspace(-5, 5, 500)

# Create a quadratic relationship with some noise
y = 2*x**3 - 5*x**2 + 3*x + 10 + np.random.normal(0, 10, 500)

# Combine into a DataFrame
df = pd.DataFrame({'x': x, 'y': y})

# Display first few rows
print(df.head())

# Visualize
plt.scatter(x, y, color='blue', label='Data Points')
plt.title('Synthetic Dataset for Polynomial Regression')
plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.show()

# Save to CSV
df.to_csv('polynomial_regression_dataset.csv', index=False)