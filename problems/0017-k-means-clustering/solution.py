def which_centroid(p1, centroids):
    cent_len = len(centroids[0])
    X = [[(c[i]-p1[i])**2 for i in range(cent_len)] for c in centroids]
    X = [sum(i) for i in X]
    return X.index(min(X))

def find_centroid(L, initial_centroid):
    if(len(L)==0):
        return initial_centroid
    # print(L)
    n = len(L)
    F = [0 for i in range(len(L[0]))]
    # print(L)
    for i in L:
        for j in range(len(i)):
            F[j]+= i[j]
    for i in range(len(F)):
        F[i]/=n
    # print(L, F)
    return tuple(F)

def k_means_clustering(points: list[tuple[float, ...]], k: int, initial_centroids: list[tuple[float, ...]], max_iterations: int) -> list[tuple[float, ...]]:
    # Your code here
    final_centroids = initial_centroids[:]
    for i in range(max_iterations):
        Values = [[] for _ in final_centroids]
        for j in points:
            Values[which_centroid(j, final_centroids)].append(j)
        final_centroids = [find_centroid(Values[i], final_centroids[i]) for i in range(len(final_centroids))]
    return final_centroids
