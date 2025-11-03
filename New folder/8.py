def multiply_matrices(A,B):
    m, n = len(A), len(B[0])
    p = len(B)
    if len(A[0]) != p: raise ValueError("Incompatible")
    C = [[0]*n for _ in range(m)]
    for i in range(m):
        for j in range(n):
            for k in range(p):
                C[i][j] += A[i][k]*B[k][j]
    return C

