# 21장 웹 페이지는 어떻게 오가나: HTTP와 HTTPS

21장의 실습 파일이다. HTTP 응답과 헤더 구분 실습을 진행한다. 교재의 설명을 읽은 뒤 아래 순서대로 실행한다.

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
| 14 | [slide14_1.txt](slides/slide14_1.txt) |
| 17 | [slide17_1.txt](slides/slide17_1.txt) |
| 19 | [slide19_1.txt](slides/slide19_1.txt) |
| 23 | [slide23_1.txt](slides/slide23_1.txt) |
| 27 | [slide27_1.txt](slides/slide27_1.txt) |
| 30 | [slide30_1.txt](slides/slide30_1.txt) |
| 35 | [slide35_1.txt](slides/slide35_1.txt) |
| 38 | [slide38_1.txt](slides/slide38_1.txt) |
| 39 | [slide39_1.txt](slides/slide39_1.txt) |
| 40 | [slide40_1.txt](slides/slide40_1.txt) |
| 41 | [slide41_1.txt](slides/slide41_1.txt) |
| 42 | [slide42_1.txt](slides/slide42_1.txt) |
| 43 | [slide43_1.txt](slides/slide43_1.txt) |
| 44 | [slide44_1.txt](slides/slide44_1.txt) |

발췌 코드와 명령, 출력은 설명용으로 일부 선언과 설정이 생략될 수 있다. 독립 실습은 실제 프로토콜의 완전한 구현이 아니다.

## HTTP와 TLS 실습

```bash
sudo apt install nginx openssl curl iproute2
bash mkcert.sh
cp pki/ca.pem .
sudo bash topo.sh up
sudo bash svc.sh
sudo ip netns exec home curl -sv -o /dev/null http://www.example.com/mypage
sudo ip netns exec home openssl s_client -connect www.example.com:443 -servername www.example.com -CAfile ca.pem -verify_hostname www.example.com -verify_return_error -brief </dev/null
sudo ip netns exec home curl -sv --cacert ca.pem https://www.example.com/tours/jeju
sudo bash topo.sh down
```

HTTP/2를 지원하는 Ubuntu의 curl과 nginx를 사용한다. 인증 기관 및 서버 키는 실습용으로만 사용하고 시스템 신뢰 저장소에 등록하지 않는다. 생성 시점에 따라 인증서 유효 기간이 달라진다. 운영 망에서는 실행하지 않는다.

