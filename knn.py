import pandas as pd
from sklearn.neighbors import NearestNeighbors

def recommend_files(data_path, user_behavior, n_recommendations=2):
    """
    Recommend files based on user behavior using K-Nearest Neighbors.

    Parameters:
        data_path (str): Path to the JSON file containing file metadata.
        user_behavior (list): A list of features [hour, day, size_kb, frequency].
        n_recommendations (int): Number of similar files to recommend.

    Returns:
        list: Recommended file names.
    """
    # Import Data
    data = pd.read_json(data_path)

    # Prepare features
    features = data[["hour", "day", "size_kb", "frequency"]]

    # Train KNN
    knn = NearestNeighbors(n_neighbors=n_recommendations)
    knn.fit(features)

    # Find nearest neighbors
    distances, indices = knn.kneighbors([user_behavior])

    # Recommend file names
    recommended_files = data.iloc[indices[0]]["file"].tolist()
    return recommended_files
