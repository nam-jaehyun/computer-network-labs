# 독립 실습: Dijkstra 최단 경로
import heapq
g={"office":[("dc",10),("busan",100)],"dc":[("busan",10)],"busan":[]}
q=[(0,"office")];dist={}
while q:
    d,u=heapq.heappop(q)
    if u in dist:continue
    dist[u]=d
    for v,w in g[u]:heapq.heappush(q,(d+w,v))
assert dist["busan"]==20
print(dist)
