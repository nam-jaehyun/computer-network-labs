# 독립 실습: DNS 이름 인코딩
name="www.example.com"
wire=b"".join(bytes([len(x)])+x.encode("ascii") for x in name.split("."))+b"\0"
assert wire==b"\x03www\x07example\x03com\x00"
print(wire.hex())
