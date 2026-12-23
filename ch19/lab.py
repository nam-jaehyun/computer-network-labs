# 독립 실습: TCP Stream에서 줄 경계 복원
import socket
a,b=socket.socketpair()
with a,b:
    a.sendall(b"LOOKUP K7")
    a.sendall(b"Q2M9\nLOOKUP P3X8D1\n")
    a.shutdown(socket.SHUT_WR)
    with b.makefile("rb") as f:
        assert f.readline()==b"LOOKUP K7Q2M9\n"
        assert f.readline()==b"LOOKUP P3X8D1\n"
        assert f.readline()==b""
print("two requests reconstructed")
