# 독립 실습: TCP 누적 ACK
start=1000
segments=[100,150,50]
ack=start
for length in segments:
    ack+=length
    print(ack)
assert ack==1300
