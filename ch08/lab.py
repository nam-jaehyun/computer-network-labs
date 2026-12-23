# 독립 실습: Switch MAC Learning
table={}
def forward(src,dst,port):
    table[src]=port
    return [p for p in (1,2,3) if p!=port] if dst not in table else ([table[dst]] if table[dst]!=port else [])
assert forward("A","B",1)==[2,3]
assert forward("B","A",2)==[1]
print(table)
