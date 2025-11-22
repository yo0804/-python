import heapq

INF = 0x3f3f3f3f

def dijkstra(n, s, h, e, w, ne):
    dis = [INF] * (n + 1)
    vis = [0] * (n + 1)

    dis[s] = 0
    pq = [(0, s)]   # (distance, node)

    while pq:
        d, x = heapq.heappop(pq)
        if vis[x]:
            continue
        vis[x] = 1

        i = h[x]
        while i != -1:
            to = e[i]
            wgt = w[i]
            if dis[to] > dis[x] + wgt:
                dis[to] = dis[x] + wgt
                heapq.heappush(pq, (dis[to], to))
            i = ne[i]
    return dis

n, m, s = map(int, input().split())

maxn = m * 2 + 5
e = [0] * maxn
w = [0] * maxn
ne = [0] * maxn
h = [-1] * (n + 1)

idx = 1

for _ in range(m):
    a, b, c = map(int, input().split())
    e[idx] = b
    w[idx] = c
    ne[idx] = h[a]
    h[a] = idx
    idx += 1
dis = dijkstra(n, s, h, e, w, ne)

print(" ".join(map(str, dis[1:])))