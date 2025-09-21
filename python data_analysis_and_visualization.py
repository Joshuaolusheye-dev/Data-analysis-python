import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_iris
import numpy as np

# Set seaborn style for better visuals
sns.set_style("whitegrid")

# --- Task 1: Load and Explore the Dataset ---
print("--- Task 1: Loading and Exploring the Dataset ---")
try:
    # Load the Iris dataset from scikit-learn
    iris_data = load_iris(as_frame=True)
    df = iris_data.frame
    df['species'] = iris_data.target_names[iris_data.target]
    print("Dataset loaded successfully.")

    # Display the first few rows to inspect the data
    print("\nFirst 5 rows of the dataset:")
    print(df.head())

    # Explore the structure of the dataset
    print("\nDataset Information:")
    df.info()

    # Check for missing values
    print("\nMissing values count per column:")
    print(df.isnull().sum())

    # The Iris dataset is clean with no missing values, so no cleaning is needed.
    # If there were missing values, we could handle them like this:
    # df.dropna(inplace=True)  # To drop rows with missing values
    # df.fillna(df.mean(), inplace=True) # To fill with the mean of the column

except FileNotFoundError:
    print("Error: Dataset file not found. Please make sure the file is in the correct directory.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")

# --- Task 2: Basic Data Analysis ---
print("\n--- Task 2: Basic Data Analysis ---")

# Compute basic statistics of the numerical columns
print("Statistical summary of numerical columns:")
print(df.describe())

# Group by 'species' and compute the mean of 'sepal length (cm)'
print("\nAverage sepal length per species:")
sepal_length_by_species = df.groupby('species')['sepal length (cm)'].mean()
print(sepal_length_by_species)

# Group by 'species' and compute the average of all numerical columns
print("\nAverage measurements for each species:")
avg_by_species = df.groupby('species').mean()
print(avg_by_species)

# Findings:
# - There are three species in the dataset: setosa, versicolor, and virginica.
# - On average, 'virginica' has the longest sepal and petal length, while 'setosa' has the shortest.
# - 'setosa' also has a lower standard deviation for most features, indicating its measurements are more consistent.

# --- Task 3: Data Visualization ---
print("\n--- Task 3: Data Visualization ---")

# 1. Bar Chart: Average Petal Length per Species
avg_petal_length = df.groupby('species')['petal length (cm)'].mean()
plt.figure(figsize=(8, 6))
avg_petal_length.plot(kind='bar', color=['skyblue', 'salmon', 'lightgreen'])
plt.title('Average Petal Length of Iris Species')
plt.xlabel('Species')
plt.ylabel('Average Petal Length (cm)')
plt.xticks(rotation=0)
plt.show()

# 2. Histogram: Distribution of Sepal Width
plt.figure(figsize=(8, 6))
plt.hist(df['sepal width (cm)'], bins=10, color='purple', edgecolor='black')
plt.title('Distribution of Sepal Width')
plt.xlabel('Sepal Width (cm)')
plt.ylabel('Frequency')
plt.show()

# 3. Scatter Plot: Sepal Length vs. Petal Length
plt.figure(figsize=(10, 8))
sns.scatterplot(x='sepal length (cm)', y='petal length (cm)', hue='species', data=df, palette='viridis', s=100)
plt.title('Sepal Length vs. Petal Length by Species')
plt.xlabel('Sepal Length (cm)')
plt.ylabel('Petal Length (cm)')
plt.legend(title='Species')
plt.show()

# 4. Line Chart (Simulated Time Series)
# Since the Iris dataset does not have a time component, we will simulate a line chart.
# Let's imagine we are tracking the sepal length of the first 20 flowers.
simulated_data = df.head(20).reset_index()
plt.figure(figsize=(12, 6))
plt.plot(simulated_data.index, simulated_data['sepal length (cm)'], marker='o', linestyle='-', color='b')
plt.title('Simulated Trend: Sepal Length of First 20 Flowers')
plt.xlabel('Flower Index')
plt.ylabel('Sepal Length (cm)')
plt.grid(True)
plt.show()
