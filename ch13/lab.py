# 독립 실습: NAT64 주소 합성과 IPv6 압축
import ipaddress
v4=ipaddress.IPv4Address("203.0.113.25")
v6=ipaddress.IPv6Address(int(ipaddress.IPv6Address("64:ff9b::"))|int(v4))
assert str(v6)=="64:ff9b::cb00:7119"
print(v6)
