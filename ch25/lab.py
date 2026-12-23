# 독립 실습: Token Bucket 모델
tokens=1000;capacity=1000;rate=500
def refill(dt):
    global tokens
    tokens=min(capacity,tokens+rate*dt)
def consume(size):
    global tokens
    if size>tokens:return False
    tokens-=size;return True
assert consume(800) and not consume(300)
refill(1)
assert consume(300)
print(tokens)
