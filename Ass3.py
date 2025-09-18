# Write a python program the Categorical values in numeric format for a given dataset.(iris dataset)

import pandas as pd
from sklearn.datasets import load_iris
from sklearn.preprocessing import LabelEncoder

# Step 1: Load the iris dataset
iris = load_iris()
df = pd.DataFrame(data=iris.data, columns=iris.feature_names)

# Step 2: Add the species column using human-readable names
df['species']=[iris.target_names[i] for i in iris.target]

# Step 3: Label Encode the 'species' column
le = LabelEncoder()
df['species_encoded'] = le.fit_transform(df['species'])

# Step 4: Display the original and encoded data
print("Original DataFrame with Categorical 'species':")
print(df[['species']].head())
print("\nDataFrame after Label Encoding:")
print(df[['species', 'species_encoded']].head())

# Step 5: Show label mapping
print("\nLabel Encoding Mapping:")
for class_label, encoded_val in zip(le.classes_,le.transform(le.classes_)):print(f"{class_label} → {encoded_val}")


'''
Original DataFrame with Categorical 'species':
  species
0  setosa
1  setosa
2  setosa
3  setosa
4  setosa

DataFrame after Label Encoding:
  species  species_encoded
0  setosa                0
1  setosa                0
2  setosa                0
3  setosa                0
4  setosa                0

Label Encoding Mapping:
setosa → 0
versicolor → 1
virginica → 2
'''