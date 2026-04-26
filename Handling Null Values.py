import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

db = pd.read_csv('country_vaccinations.csv')
# Check for null values
print(db.isnull().sum())
# Visualize null values using a heatmap
plt.figure(figsize=(12, 6))
sns.heatmap(db.isnull(), cbar=False, cmap='viridis')
plt.title('Heatmap of Null Values in the Dataset')
plt.show()
# Handle null values by filling them with the mean of the column
db['daily_vaccinations'] = db['daily_vaccinations'].fillna(db['daily_vaccinations'].mean())
# Verify that null values have been handled
print(db.isnull().sum())
# Alternatively, you can drop rows with null values
db = db.dropna()
# Verify that null values have been handled

print(db.isnull().sum())
# Now you can proceed with your analysis or visualization without worrying about null values.