# 14장 패킷은 어느 길로 가나: 라우터와 라우팅의 원리

14장의 실습 파일이다. Longest Prefix Match 실습을 진행한다. 교재의 설명을 읽은 뒤 아래 순서대로 실행한다.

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

## 강의자료 코드

| 슬라이드 | 파일 |
|---:|---|
| 10 | [slide10_1.txt](slides/slide10_1.txt) |
| 11 | [slide11_1.txt](slides/slide11_1.txt) |
| 13 | [slide13_1.txt](slides/slide13_1.txt) |
| 19 | [slide19_1.txt](slides/slide19_1.txt) |
| 27 | [slide27_1.txt](slides/slide27_1.txt) |
| 28 | [slide28_1.txt](slides/slide28_1.txt) |
| 29 | [slide29_1.txt](slides/slide29_1.txt) |
| 30 | [slide30_1.txt](slides/slide30_1.txt) |
| 36 | [slide36_1.txt](slides/slide36_1.txt) |
| 37 | [slide37_1.txt](slides/slide37_1.txt) |
| 38 | [slide38_1.txt](slides/slide38_1.txt) |

발췌 코드와 명령, 출력은 설명용으로 일부 선언과 설정이 생략될 수 있다. 독립 실습은 실제 프로토콜의 완전한 구현이 아니다.

## 정적 Routing 실습

```bash
sudo bash topo.sh up
sudo ip netns exec office-gw ip route
sudo ip netns exec pc ping -c 2 -W 1 pc-busan
sudo ip netns exec office-gw ip route add 10.20.0.0/16 via 10.255.0.2
sudo ip netns exec busan-gw ip route add default via 10.255.0.1
sudo ip netns exec pc traceroute pc-busan
sudo bash topo.sh down
```

처음 ping은 의도적으로 실패한다. 양방향 경로를 설정한 뒤 성공하는지 확인한다.

