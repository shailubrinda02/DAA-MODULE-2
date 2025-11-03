def knapsack_bruteforce_binary(items, capacity):
    n = len(items)
    best_val = 0
    best_set = []
    for mask in range(1 << n):
        w = v = 0
        selected = []
        for i in range(n):
            if (mask >> i) & 1:
                w += items[i][0]
                v += items[i][1]
                selected.append(i)
        if w <= capacity and v > best_val:
            best_val = v
            best_set = selected
    return best_set, best_val
