# 독립 실습: UDP Header 직렬화
import struct
data=b"DNS"
header=struct.pack("!HHHH",37680,53,8+len(data),0)
assert struct.unpack("!HHHH",header)==(37680,53,11,0)
print((header+data).hex())  # IPv4에서 checksum 0은 생략
