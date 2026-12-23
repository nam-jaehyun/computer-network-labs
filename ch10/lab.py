# 독립 실습: IPv4 Header Checksum
import struct
def checksum(data):
    if len(data)%2:data+=b"\0"
    s=sum(struct.unpack("!%dH"%(len(data)//2),data))
    while s>>16:s=(s&65535)+(s>>16)
    return (~s)&65535
header=bytes.fromhex("4500001400010000400600000a0a0a15cb00710a")
c=checksum(header)
valid=header[:10]+struct.pack("!H",c)+header[12:]
assert checksum(valid)==0
print(hex(c))
