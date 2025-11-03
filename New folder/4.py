def tsp_bruteforce(dist):
    from math import inf
    cities = list(range(len(dist)))
    best_cost = inf
    best_path = []
    for perm in permutations(cities[1:]):
        path = [0] + list(perm) + [0]
        cost = sum(dist[path[i]][path[i+1]] for i in range(len(path)-1))
        if cost < best_cost:
            best_cost = cost
            best_path = path
    return best_path, best_cost
