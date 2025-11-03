def permutations(seq):
    res = []
    used = [False] * len(seq)
    cur = []
    def backtrack():
        if len(cur) == len(seq):
            res.append(cur.copy())
            return
        for i in range(len(seq)):
            if not used[i]:
                used[i] = True
                cur.append(seq[i])
                backtrack()
                cur.pop()
                used[i] = False
    backtrack()
    return res
