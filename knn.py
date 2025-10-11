import pandas as pd
from sklearn.neighbors import NearestNeighbors

# Import Data
data = pd.read_json("data.json")

# Prepare features
features = data[["hour", "day", "size_kb", "frequency"]]

# Train KNN
knn = NearestNeighbors(n_neighbors=2)
knn.fit(features)

# Simulate current user behavior (e.g., it's 10 AM on Monday)
current_behavior = [[10, 1, 400, 15]]  # [hour, day, size, frequency]

# Find nearest neighbors
distances, indices = knn.kneighbors(current_behavior)

# Recommend file names
recommended_files = data.iloc[indices[0]]["file"].tolist()
print("Recommended files:", recommended_files)
