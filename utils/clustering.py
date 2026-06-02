from sklearn.cluster import KMeans

def calculate_elbow(X):

    wcss = []

    for i in range(1, 11):
        model = KMeans(
            n_clusters=i,
            random_state=42,
            n_init=10
        )

        model.fit(X)
        wcss.append(model.inertia_)

    return wcss


def perform_clustering(X, n_clusters=5):

    model = KMeans(
        n_clusters=n_clusters,
        random_state=42,
        n_init=10
    )

    clusters = model.fit_predict(X)

    return clusters, model