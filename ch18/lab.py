# 독립 실습: BDP와 Window 제한
rate=100e6;rtt=.016;window=39060
bdp=rate*rtt/8
assert bdp==200000
print("BDP bytes",bdp,"window limit Mbps",window*8/rtt/1e6)
assert window*8/rtt<rate
