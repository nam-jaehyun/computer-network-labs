# 독립 실습: 독립적인 이중 경로의 가용성
a,b=.99,.99
combined=1-(1-a)*(1-b)
assert abs(combined-.9999)<1e-10
print(f"{combined*100:.2f}%") # 공통 장애가 없다는 가정
