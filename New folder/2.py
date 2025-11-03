def combinations(seq, r):
    res = []
    cur = []
    def backtrack(start):
        if len(cur) == r:
            res.append(cur.copy())
            return
        for i in range(start, len(seq)):
            cur.append(seq[i])
            backtrack(i+1)
            cur.pop()
    backtrack(0)
    return res
