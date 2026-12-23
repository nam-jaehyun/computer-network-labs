# 독립 실습: CRC 나머지와 오류 검출
def crc(bits,poly):
    x=int(bits,2);p=int(poly,2)
    while x.bit_length()>=p.bit_length():x^=p<<(x.bit_length()-p.bit_length())
    return x
msg="1101011011";poly="10011";r=crc(msg+"0"*4,poly)
frame=msg+format(r,"04b")
assert crc(frame,poly)==0
assert crc(frame[:-1]+str(1-int(frame[-1])),poly)!=0
print(frame)
