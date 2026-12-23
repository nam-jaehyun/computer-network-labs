# 독립 실습: ARP Cache와 DHCP 주소 할당 모델
leases={}
pool=iter(range(100,200))
def allocate(mac):
    if mac not in leases:leases[mac]=next(pool)
    return "10.10.10."+str(leases[mac])
assert allocate("A")=="10.10.10.100"
assert allocate("A")=="10.10.10.100" and allocate("B")=="10.10.10.101"
print(leases)
