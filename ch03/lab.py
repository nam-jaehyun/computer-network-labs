# 독립 실습: Transmission 및 Propagation Delay
packet=1500;rate=100e6;distance=300e3;speed=2e8
tx=8*packet/rate
prop=distance/speed
assert abs(tx+prop-.00162)<1e-12
print(f"delay={(tx+prop)*1000:.2f} ms")
