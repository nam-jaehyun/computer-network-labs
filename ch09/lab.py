# 독립 실습: VLAN 별 Broadcast Domain
ports={1:10,2:10,3:20,4:20}
def flood(port):return [p for p,v in ports.items() if v==ports[port] and p!=port]
assert flood(1)==[2] and flood(3)==[4]
print(flood(1),flood(3))
