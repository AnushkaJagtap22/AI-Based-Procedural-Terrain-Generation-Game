import numpy as np

class KMeansBiomeAI:
    def __init__(self, k=4, max_iters=20):
        self.k = k
        self.max_iters = max_iters
        self.centroids = None

    def fit(self, data):
        indices = np.random.choice(len(data), self.k, replace=False)
        self.centroids = data[indices]

        for _ in range(self.max_iters):
            clusters = self.predict(data)
            new_centroids = []
            for i in range(self.k):
                points = data[clusters == i]
                if len(points) == 0:
                    new_centroids.append(self.centroids[i])
                else:
                    new_centroids.append(points.mean(axis=0))
            self.centroids = np.array(new_centroids)

    def predict(self, data):
        distances = np.linalg.norm(
            data[:, None] - self.centroids[None, :], axis=2
        )
        return np.argmin(distances, axis=1)
