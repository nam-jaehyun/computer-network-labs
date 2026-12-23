# 독립 실습: Ethernet MAC 주소 분류
def kind(mac):
    b=bytes.fromhex(mac.replace(":",""))
    return "broadcast" if b==bytes([255])*6 else "multicast" if b[0]&1 else "unicast"
assert kind("ff:ff:ff:ff:ff:ff")=="broadcast"
assert kind("01:00:5e:00:00:fb")=="multicast"
assert kind("02:00:00:00:00:01")=="unicast"
print("MAC address classes OK")
