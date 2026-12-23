# 독립 실습: Firewall 기본 차단 정책 모델
rules={("tcp",80):"allow",("tcp",443):"allow"}
def policy(proto,port):return rules.get((proto,port),"drop")
assert policy("tcp",80)=="allow" and policy("tcp",22)=="drop"
print(policy("tcp",80),policy("tcp",22))
