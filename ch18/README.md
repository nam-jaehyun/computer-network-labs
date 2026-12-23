# 18장 얼마나 빨리 보내도 되나: TCP 흐름 제어와 혼잡 제어

18장의 실습 파일이다. BDP와 Window 제한 실습을 진행한다. 교재의 설명을 읽은 뒤 아래 순서대로 실행한다.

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

## 강의자료 코드

| 슬라이드 | 파일 |
|---:|---|
| 23 | [slide23_1.txt](slides/slide23_1.txt) |
| 28 | [slide28_1.txt](slides/slide28_1.txt) |
| 35 | [slide35_1.txt](slides/slide35_1.txt) |
| 36 | [slide36_1.txt](slides/slide36_1.txt) |
| 37 | [slide37_1.txt](slides/slide37_1.txt) |

발췌 코드와 명령, 출력은 설명용으로 일부 선언과 설정이 생략될 수 있다. 독립 실습은 실제 프로토콜의 완전한 구현이 아니다.

## TCP Flow Control과 Congestion Control 실습

```bash
sudo apt install iproute2 iperf3
sudo bash topo.sh up
sudo ip netns exec web iperf3 -s -D
sudo ip netns exec pc iperf3 -c www.example.com -R -t 10 --cport 50000
```

다른 터미널에서 측정 중 `sudo ip netns exec web ss -tin dport = :50000`을 실행한다. 이어 PC Namespace의 tcp_rmem 원래 값을 기록한 뒤 교재 순서대로 64 KiB 제한 및 원래 값 복원, ISP의 cust0에 손실 1% 추가를 수행한다.

```bash
sudo ip netns exec isp tc qdisc change dev cust0 root netem delay 3ms rate 100mbit loss 1%
sudo ip netns exec pc iperf3 -c www.example.com -R -t 10 --cport 50000
sudo bash topo.sh down
```

수치는 Kernel, TCP 설정 및 VM 부하에 따라 달라진다.

