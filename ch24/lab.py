# 독립 실습: HMAC 무결성 검증
import hashlib,hmac
key=b"educational-demo-only";msg=b"reservation=K7Q2M9"
tag=hmac.digest(key,msg,"sha256")
assert hmac.compare_digest(tag,hmac.digest(key,msg,"sha256"))
assert not hmac.compare_digest(tag,hmac.digest(key,msg+b"!", "sha256"))
print(tag.hex())
