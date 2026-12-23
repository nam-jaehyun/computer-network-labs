# 독립 실습: HTTP 응답과 헤더 구분
raw=b"HTTP/1.1 200 OK\r\nContent-Length: 5\r\n\r\nhello"
head,body=raw.split(b"\r\n\r\n",1)
assert head.split(b"\r\n")[0]==b"HTTP/1.1 200 OK" and len(body)==5
print(head.decode(),body.decode())
