# Write a python program to Prepare Scatter Plot (Use Forge Dataset / Iris Dataset) 

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from sklearn.datasets import load_iris

# Step 1: Load the iris dataset
column_names = ['sepal_length', 'sepal_width', 'petal_length', 'petal_width']

iris = load_iris()

df = pd.DataFrame(data=iris.data,columns=column_names)
df['spices'] = iris.target

# Step 2: Dislay the first 5 rows
print("First 5 rows of the iris dataset.")
print(df.head())

# Step 3: Create a scatter plot: Sepal Length vs Sepal Width
plt.figure(figsize=(8,6))
sns.scatterplot(data=df, x='sepal_length', y='sepal_width', hue='species', palette='Set2')
plt.title('Scatter Plot: Sepal Length vs Sepal WIdth (iris Dataset)')
plt.xlabel('Sepal Length (cm)')
plt.ylabel('Sepal Width (cm)')
plt.grid(True)
plt.show()