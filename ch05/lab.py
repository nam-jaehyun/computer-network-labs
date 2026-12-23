# 독립 실습: Manchester 부호화
bits="10110"
signal="".join("01" if b=="1" else "10" for b in bits)
decoded="".join("1" if signal[i:i+2]=="01" else "0" for i in range(0,len(signal),2))
assert decoded==bits
print(bits,signal,decoded)
