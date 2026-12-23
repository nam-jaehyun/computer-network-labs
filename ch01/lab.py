# 독립 실습: Topology와 경로 탐색
from collections import deque
g={"pc":["switch"],"switch":["pc","router"],"router":["switch","server"],"server":["router"]}
q=deque([["pc"]]);seen={"pc"}
while q:
    p=q.popleft()
    if p[-1]=="server":break
    for v in g[p[-1]]:
        if v not in seen:seen.add(v);q.append(p+[v])
assert p==["pc","switch","router","server"]
print(" -> ".join(p))
