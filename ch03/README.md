# 3장 느리다는 말을 숫자로: 네트워크 성능과 트래픽 측정

3장의 실습 파일이다. Transmission 및 Propagation Delay 실습을 진행한다. 교재의 설명을 읽은 뒤 아래 순서대로 실행한다.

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

## 강의자료 코드

| 슬라이드 | 파일 |
|---:|---|
| 16 | [slide16_1.txt](slides/slide16_1.txt) |
| 17 | [slide17_1.txt](slides/slide17_1.txt) |
| 21 | [slide21_1.txt](slides/slide21_1.txt) |
| 27 | [slide27_1.txt](slides/slide27_1.txt) |
| 33 | [slide33_1.txt](slides/slide33_1.txt) |
| 35 | [slide35_1.txt](slides/slide35_1.txt) |
| 37 | [slide37_1.txt](slides/slide37_1.txt) |
| 38 | [slide38_1.txt](slides/slide38_1.txt) |
| 39 | [slide39_1.txt](slides/slide39_1.txt) |

발췌 코드와 명령, 출력은 설명용으로 일부 선언과 설정이 생략될 수 있다. 독립 실습은 실제 프로토콜의 완전한 구현이 아니다.

## 가상 망 실습

```bash
sudo apt install iproute2 iputils-ping tcpdump tshark curl python3
python3 mkdownload.py
sudo bash topo.sh up
sudo ip netns exec web python3 -m http.server 80 --directory www &
sudo ip netns exec pc ping -c 3 www.example.com
sudo ip netns exec pc curl -o /dev/null -w '%{speed_download}\n' http://www.example.com/download/brochure.pdf
sudo bash topo.sh down
```

교재의 캡처 명령은 PC Namespace의 eth0에서 실행한다. 결과는 VM의 부하 등에 따라 달라진다.

