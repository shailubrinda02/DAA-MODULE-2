def knapsack_bruteforce_combinations(items, capacity):
    best_val = 0
    best_set = []
    n = len(items)
    for r in range(n+1):
        for combo in combinations(range(n), r):
            w = sum(items[i][0] for i in combo)
            v = sum(items[i][1] for i in combo)
            if w <= capacity and v > best_val:
                best_val = v
                best_set = combo
    return best_set, best_val
