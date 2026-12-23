# 독립 실습: MIME Base64 인코딩
import base64
data="예약 확인".encode("utf-8")
enc=base64.b64encode(data)
assert base64.b64decode(enc)==data
print(enc.decode()) # 암호화가 아니라 전송용 인코딩
