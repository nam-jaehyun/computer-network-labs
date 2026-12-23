CC ?= cc
CFLAGS ?= -std=gnu11 -Wall -Wextra -O2
PROGRAMS = rsvd rsv rsvd_fork rsvd_udp rsv_udp stream_cli stream_srv line_srv
all: $(PROGRAMS)
$(PROGRAMS): %: %.c net.h
	$(CC) $(CFLAGS) $< -o $@
rsvd_fork: rsvd.c
clean:
	rm -f $(PROGRAMS)
.PHONY: all clean
