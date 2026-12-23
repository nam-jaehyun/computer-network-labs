# 독립 실습: Subnetting과 CIDR
import ipaddress
net=ipaddress.ip_network("10.20.20.64/27")
assert str(net.broadcast_address)=="10.20.20.95" and len(list(net.hosts()))==30
assert len(list(ipaddress.ip_network("198.51.100.0/31").hosts()))==2
print(net,net.broadcast_address,len(list(net.hosts())))
