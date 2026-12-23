# 19장 프로그램에서 어떻게 통신하나: 소켓 프로그래밍

19장의 실습 파일이다. TCP Stream에서 줄 경계 복원 실습을 진행한다. 교재의 설명을 읽은 뒤 아래 순서대로 실행한다.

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
| 13 | [13.txt](snippets/13.txt) | txt |
| 14 | [14.txt](snippets/14.txt) | txt |
| 15 | [15.txt](snippets/15.txt) | txt |
| 16 | [16.txt](snippets/16.txt) | txt |
| 17 | [17.txt](snippets/17.txt) | txt |

## 강의자료 코드

| 슬라이드 | 파일 |
|---:|---|
| 10 | [slide10_1.txt](slides/slide10_1.txt) |
| 15 | [slide15_1.txt](slides/slide15_1.txt) |
| 17 | [slide17_1.txt](slides/slide17_1.txt) |
| 18 | [slide18_1.txt](slides/slide18_1.txt) |
| 19 | [slide19_1.txt](slides/slide19_1.txt) |
| 20 | [slide20_1.txt](slides/slide20_1.txt) |
| 21 | [slide21_1.txt](slides/slide21_1.txt) |
| 22 | [slide22_1.txt](slides/slide22_1.txt) |
| 23 | [slide23_1.txt](slides/slide23_1.txt) |
| 25 | [slide25_1.txt](slides/slide25_1.txt) |
| 27 | [slide27_1.txt](slides/slide27_1.txt) |
| 29 | [slide29_1.txt](slides/slide29_1.txt) |
| 30 | [slide30_1.txt](slides/slide30_1.txt) |
| 31 | [slide31_1.txt](slides/slide31_1.txt) |
| 31 | [slide31_2.txt](slides/slide31_2.txt) |
| 35 | [slide35_1.txt](slides/slide35_1.txt) |
| 36 | [slide36_1.txt](slides/slide36_1.txt) |
| 38 | [slide38_1.txt](slides/slide38_1.txt) |
| 39 | [slide39_1.txt](slides/slide39_1.txt) |
| 40 | [slide40_1.txt](slides/slide40_1.txt) |

발췌 코드와 명령, 출력은 설명용으로 일부 선언과 설정이 생략될 수 있다. 독립 실습은 실제 프로토콜의 완전한 구현이 아니다.

## Socket 프로그래밍 실습

```bash
make
sudo bash topo.sh up
sudo ip netns exec web ./rsvd
```

다른 터미널에서 같은 폴더로 이동한 뒤 실행한다.

```bash
sudo ip netns exec pc ./rsv K7Q2M9
sudo ip netns exec pc ./rsv A1B2C3
sudo ip netns exec pc ./rsv K7Q2M9 7701
```

세 번째 명령은 연결 거부를 확인하는 실습이다. 서버를 종료한 뒤 rsvd_fork, rsvd_udp 또는 stream_srv, line_srv로 바꾸어 교재의 단계를 진행한다. UDP 클라이언트는 rsv_udp, Stream 실습 클라이언트는 stream_cli를 사용한다. 모든 서버는 동시에 같은 포트를 사용하지 않는다.

```bash
sudo bash topo.sh down
make clean
```

기본 C 예제는 부분 송수신, 중간 EOF, EINTR, 크기 제한을 처리한다. 교재의 발췌 예제와 실행용 구현이 다를 수 있다.

