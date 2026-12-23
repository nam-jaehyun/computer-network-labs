# 독립 실습: Longest Prefix Match
import ipaddress
routes=[("0.0.0.0/0","ISP"),("10.0.0.0/8","unreachable"),("10.20.0.0/16","busan")]
def lookup(addr):
    ip=ipaddress.ip_address(addr)
    return max(((ipaddress.ip_network(n).prefixlen,d) for n,d in routes if ip in ipaddress.ip_network(n)))[1]
assert lookup("10.20.10.21")=="busan" and lookup("203.0.113.10")=="ISP"
print(lookup("10.20.10.21"))
