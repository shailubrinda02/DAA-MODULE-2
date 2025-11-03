def closest_pair(points):
    import math
    def dist(p,q): return math.hypot(p[0]-q[0], p[1]-q[1])
    points.sort()
    def helper(pts):
        if len(pts) <= 3:
            return min(((p,q,dist(p,q)) for i,p in enumerate(pts) for q in pts[i+1:]), key=lambda x:x[2])
        mid = len(pts)//2
        L = pts[:mid]
        R = pts[mid:]
        (p1,q1,d1) = helper(L)
        (p2,q2,d2) = helper(R)
        d = min(d1,d2)
        strip = [p for p in pts if abs(p[0]-pts[mid][0])<d]
        strip.sort(key=lambda x:x[1])
        min_pair = (p1,q1,d)
        for i in range(len(strip)):
            for j in range(i+1,min(i+7,len(strip))):
                if dist(strip[i],strip[j])<min_pair[2]:
                    min_pair = (strip[i],strip[j],dist(strip[i],strip[j]))
        return min_pair
    return helper(points)
