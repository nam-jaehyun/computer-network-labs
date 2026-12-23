# 독립 실습: Encapsulation과 Header 길이
data=bytes(100)
tcp=bytes(20)+data
ip=bytes(20)+tcp
frame=bytes(14)+ip+bytes(4)
assert len(frame)==158 and frame[14+20+20:-4]==data
print(len(data),len(tcp),len(ip),len(frame))
