# computer-network-labs

『컴퓨터 네트워크』의 예제 및 실습 코드 저장소입니다. 네트워크 기초와 물리 계층, 데이터 링크, IP Routing, TCP·UDP, 응용 프로토콜과 보안 및 운영까지 직접 실행하고 동작을 확인합니다.

장별 README에 따라 실습합니다. `lab.py`는 독립 실행용 예제이며, `snippets/`는 교재 코드와 명령 및 출력 예시입니다. `slides/`는 강의자료의 코드 상자입니다.

```bash
git clone https://github.com/nam-jaehyun/computer-network-labs
cd computer-network-labs
```

## 장별 폴더

| 폴더 | 교재 | 실습 내용 | 원문 블록 |
|---|---|---|---:|
| [ch01](ch01/) | 1장 예약 페이지는 어떻게 열리나: 컴퓨터 네트워크란 무엇인가 | Topology와 경로 탐색 | 2 |
| [ch02](ch02/) | 2장 규칙을 어떻게 나누나: 프로토콜과 계층 모델 | Encapsulation과 Header 길이 | 1 |
| [ch03](ch03/) | 3장 느리다는 말을 숫자로: 네트워크 성능과 트래픽 측정 | Transmission 및 Propagation Delay | 10 |
| [ch04](ch04/) | 4장 소리는 어떻게 신호가 되나: 데이터와 신호, 전송 방식 | Nyquist와 Shannon 용량 | 4 |
| [ch05](ch05/) | 5장 비트를 어떻게 실어 보내나: 부호화, 변조, 다중화 | Manchester 부호화 | 2 |
| [ch06](ch06/) | 6장 프레임 경계를 어떻게 찾나: 데이터 링크 계층의 프레이밍과 오류 제어 | CRC 나머지와 오류 검출 | 6 |
| [ch07](ch07/) | 7장 같은 매체를 어떻게 나눠 쓰나: MAC, 이더넷과 무선 LAN | Ethernet MAC 주소 분류 | 3 |
| [ch08](ch08/) | 8장 스위치는 어디로 보내나: 허브, 스위치와 STP | Switch MAC Learning | 6 |
| [ch09](ch09/) | 9장 한 LAN을 어떻게 나누나: VLAN과 네트워크 분리 | VLAN 별 Broadcast Domain | 7 |
| [ch10](ch10/) | 10장 주소로 어떻게 찾아가나: IPv4 주소와 패킷 | IPv4 Header Checksum | 7 |
| [ch11](ch11/) | 11장 주소 블록을 어떻게 나누나: 서브네팅과 CIDR | Subnetting과 CIDR | 8 |
| [ch12](ch12/) | 12장 이웃의 MAC을 어떻게 아나: ARP, ICMP, DHCP | ARP Cache와 DHCP 주소 할당 모델 | 12 |
| [ch13](ch13/) | 13장 주소가 모자라면: NAT과 IPv6 | NAT64 주소 합성과 IPv6 압축 | 6 |
| [ch14](ch14/) | 14장 패킷은 어느 길로 가나: 라우터와 라우팅의 원리 | Longest Prefix Match | 11 |
| [ch15](ch15/) | 15장 라우터는 길을 어떻게 배우나: 라우팅 프로토콜 | Dijkstra 최단 경로 | 8 |
| [ch16](ch16/) | 16장 어느 프로그램에 전달하나: 전송 계층과 UDP | UDP Header 직렬화 | 13 |
| [ch17](ch17/) | 17장 잃은 데이터를 어떻게 복구하나: TCP 연결 관리와 신뢰성 있는 데이터 전송 | TCP 누적 ACK | 6 |
| [ch18](ch18/) | 18장 얼마나 빨리 보내도 되나: TCP 흐름 제어와 혼잡 제어 | BDP와 Window 제한 | 5 |
| [ch19](ch19/) | 19장 프로그램에서 어떻게 통신하나: 소켓 프로그래밍 | TCP Stream에서 줄 경계 복원 | 17 |
| [ch20](ch20/) | 20장 이름은 어떻게 주소가 되나: DNS | DNS 이름 인코딩 | 11 |
| [ch21](ch21/) | 21장 웹 페이지는 어떻게 오가나: HTTP와 HTTPS | HTTP 응답과 헤더 구분 | 10 |
| [ch22](ch22/) | 22장 메일은 어떻게 전달되나: 이메일과 파일 전송 | MIME Base64 인코딩 | 10 |
| [ch23](ch23/) | 23장 무엇이 통신을 위협하나: 네트워크 위협과 경계 방어 | Firewall 기본 차단 정책 모델 | 5 |
| [ch24](ch24/) | 24장 어떻게 안전하게 보내나: 암호와 보안 프로토콜 | HMAC 무결성 검증 | 6 |
| [ch25](ch25/) | 25장 트래픽이 몰리면: 트래픽 관리와 로드 밸런싱 | Token Bucket 모델 | 6 |
| [ch26](ch26/) | 26장 망 전체를 어떻게 설계하나: 종합 네트워크 설계의 큰 그림 | 독립적인 이중 경로의 가용성 | 2 |

## 가상 망 실습

3·12·14·18·19·21장에는 교재의 단계에 맞춘 `topo.sh`와 필요한 보조 파일이 있습니다. 공통 Namespace 구성은 [common/topo.sh](common/topo.sh)를 참고합니다. 한 번에 한 장만 실행하고, 끝나면 반드시 해당 장에서 `sudo bash topo.sh down`으로 정리합니다. 같은 이름의 Namespace가 이미 있으면 스크립트는 중단합니다.

## 실습 환경

- Python 3.9 이상을 사용합니다. 독립 실습은 표준 라이브러리만 사용합니다.
- Namespace 실습은 Ubuntu 24.04 전용 VM에서 수행합니다. macOS 또는 Windows에서는 Linux VM을 사용합니다.
- 실습용 가상 주소와 이름을 사용합니다. 실제 인터넷 서비스나 운영 네트워크에 실습 명령을 적용하지 않습니다.
- 관리자 권한이 필요한 실습은 장별 README의 안내를 따라 전용 VM에서 수행하고 정리합니다.

## 실행 순서

예를 들어 1장 실습은 다음과 같이 실행합니다.

```bash
cd ch01
python3 lab.py
```

## 참고

- 실습에 표시된 캡처 결과, 시간과 처리량은 환경에 따라 달라집니다.
- 발췌 코드에는 보조 함수와 설정이 생략될 수 있습니다. 실행용 예제와 구분합니다.

## License

[MIT License](LICENSE)
