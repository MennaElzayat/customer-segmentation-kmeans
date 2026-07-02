# K-Means Customer Clustering
import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
import pickle

def segment_customers():
    # Generate mock RFM data
    np.random.seed(42)
    n_customers = 500
    data = pd.DataFrame({
        'Recency': np.random.exponential(50, n_customers),
        'Frequency': np.random.poisson(5, n_customers) + 1,
        'Monetary': np.random.lognormal(5, 1, n_customers)
    })
    
    # Scale values
    scaler = StandardScaler()
    scaled_data = scaler.fit_transform(data)
    
    # K-Means
    kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)
    clusters = kmeans.fit_predict(scaled_data)
    
    # PCA for viz
    pca = PCA(n_components=2)
    pca_data = pca.fit_transform(scaled_data)
    
    print("K-Means fit successfully. Assigned clusters labels 0-3.")
    print("Explained variance ratio of first 2 PC:", pca.explained_variance_ratio_)
    
    with open('models/kmeans_model.pkl', 'wb') as f:
        pickle.dump((scaler, kmeans, pca), f)
    print("Clustering artifacts saved to models/kmeans_model.pkl")

if __name__ == '__main__':
    segment_customers()
