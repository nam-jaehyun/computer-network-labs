# 12장 이웃의 MAC을 어떻게 아나: ARP, ICMP, DHCP

12장의 실습 파일이다. ARP Cache와 DHCP 주소 할당 모델 실습을 진행한다. 교재의 설명을 읽은 뒤 아래 순서대로 실행한다.

## 파일

| 파일 | 내용 |
|---|---|
| [lab.py](lab.py) | 독립 실행용 Python 실습 |
| [snippets/](snippets/) | 교재에 나온 코드 조각과 실행 결과 |
| [slides/](slides/) | 강의자료 코드 및 실행 결과 |

## 실행 순서

```bash
python3 lab.py
```

확인: 실행 결과를 교재의 설명과 비교한다. 검증 조건을 만족하지 못하면 프로그램이 오류로 종료된다.

## 교재 코드

| 번호 | 파일 | 종류 |
|---:|---|---|
| 1 | [01.txt](snippets/01.txt) | txt |
| 2 | [02.txt](snippets/02.txt) | txt |
| 3 | [03.txt](snippets/03.txt) | txt |
| 4 | [04.txt](snippets/04.txt) | txt |
| 5 | [05.txt](snippets/05.txt) | txt |
| 6 | [06.txt](snippets/06.txt) | txt |
| 7 | [07.txt](snippets/07.txt) | txt |
| 8 | [08.txt](snippets/08.txt) | txt |
| 9 | [09.txt](snippets/09.txt) | txt |
| 10 | [10.txt](snippets/10.txt) | txt |
| 11 | [11.txt](snippets/11.txt) | txt |
| 12 | [12.txt](snippets/12.txt) | txt |

## 강의자료 코드

| 슬라이드 | 파일 |
|---:|---|
| 8 | [slide08_1.txt](slides/slide08_1.txt) |
| 11 | [slide11_1.txt](slides/slide11_1.txt) |
| 12 | [slide12_1.txt](slides/slide12_1.txt) |
| 14 | [slide14_1.txt](slides/slide14_1.txt) |
| 21 | [slide21_1.txt](slides/slide21_1.txt) |
| 23 | [slide23_1.txt](slides/slide23_1.txt) |
| 25 | [slide25_1.txt](slides/slide25_1.txt) |
| 31 | [slide31_1.txt](slides/slide31_1.txt) |
| 32 | [slide32_1.txt](slides/slide32_1.txt) |
| 33 | [slide33_1.txt](slides/slide33_1.txt) |
| 36 | [slide36_1.txt](slides/slide36_1.txt) |
| 37 | [slide37_1.txt](slides/slide37_1.txt) |
| 38 | [slide38_1.txt](slides/slide38_1.txt) |
| 39 | [slide39_1.txt](slides/slide39_1.txt) |

발췌 코드와 명령, 출력은 설명용으로 일부 선언과 설정이 생략될 수 있다. 독립 실습은 실제 프로토콜의 완전한 구현이 아니다.

## DHCP와 ARP 실습

```bash
sudo apt install iproute2 dnsmasq dhcpcd-base iputils-ping
sudo bash topo.sh up
sudo ip netns exec office-gw dnsmasq -C dhcp.conf
sudo ip netns exec pc dhcpcd -4 -1 -C resolv.conf eth0
sudo ip netns exec pc ip -4 addr show eth0
sudo ip netns exec pc ip neigh flush dev eth0
sudo ip netns exec pc ping -c 1 office-gw
sudo ip netns exec pc ip neigh
sudo bash topo.sh down
```

전용 VM에서만 수행한다. DHCP 서버는 Namespace의 lan0에 한정한다. `-C resolv.conf`로 호스트 DNS 설정을 변경하지 않는다.

