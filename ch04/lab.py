# 독립 실습: Nyquist와 Shannon 용량
import math
b=3000;levels=4;snr=1000
nyquist=2*b*math.log2(levels)
shannon=b*math.log2(1+snr)
assert nyquist==12000 and 29000<shannon<31000
print(nyquist,shannon)
