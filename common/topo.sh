#!/usr/bin/env bash
# Isolated namespace lab. Run only in a dedicated Linux VM.
set -euo pipefail
profile=${1:?profile required}; action=${2:?use up/down}
case "$profile" in ch03|ch12|ch14|ch18|ch19|ch21) ;; *) exit 2;; esac
[[ $(uname -s) == Linux && $EUID == 0 ]] || { echo "Use sudo in a dedicated Ubuntu VM" >&2; exit 1; }
command -v ip >/dev/null
state=/run/computer-network-labs
names=(pc pc2 office-gw isp web busan-gw pc-busan home)
ns() { ip netns exec "$@"; }
cleanup() {
    [[ -f "$state/owner" ]] && [[ $(cat "$state/owner") == "$profile" ]] || { echo "No owned topology for $profile"; return 0; }
    if [[ -f "$state/names" ]]; then
        while IFS= read -r n; do
            [[ -n "$n" ]] || continue
            while IFS= read -r pid; do [[ -z "$pid" ]] || kill "$pid" 2>/dev/null || true; done < <(ip netns pids "$n" 2>/dev/null || true)
            ip netns del "$n" 2>/dev/null || true
            if [[ -f /etc/netns/"$n"/.computer-network-labs ]]; then
                rm -f /etc/netns/"$n"/hosts /etc/netns/"$n"/.computer-network-labs
                rmdir /etc/netns/"$n" 2>/dev/null || true
            fi
        done < "$state/names"
    fi
    rm -f "$state/owner" "$state/names"
    rmdir "$state" 2>/dev/null || true
}
[[ "$action" == down ]] && { cleanup; exit 0; }
[[ "$action" == up ]] || exit 2
[[ ! -e "$state" ]] || { echo "Existing lab: run its topo.sh down first"; exit 1; }
for n in "${names[@]}"; do
    if ip netns list | awk '{print $1}' | grep -Fxq "$n" || [[ -e /etc/netns/"$n" ]]; then
        echo "Refusing to overwrite existing namespace/config: $n" >&2; exit 1
    fi
done
mkdir "$state"; echo "$profile" > "$state/owner"; : > "$state/names"
trap 'cleanup' ERR
for n in "${names[@]}"; do
    ip netns add "$n"; echo "$n" >> "$state/names"
    ns "$n" ip link set lo up
    mkdir -p /etc/netns/"$n"
    touch /etc/netns/"$n"/.computer-network-labs
    cat > /etc/netns/"$n"/hosts <<'HOSTS'
127.0.0.1 localhost
::1 localhost
10.10.10.21 pc-seoyun pc
10.10.10.22 pc-taemin pc2
10.10.10.1 office-gw
198.51.100.1 isp-gw isp
203.0.113.10 www.example.com web
10.20.10.21 pc-busan
10.255.0.2 busan-gw
192.0.2.77 home
HOSTS
done
# veth names live in their target namespace, avoiding global host interfaces.
link() {
    local a=$1 x=$2 b=$3 y=$4
    ip link add "$x" netns "$a" type veth peer name "$y" netns "$b"
    ns "$a" ip link set "$x" up
    ns "$b" ip link set "$y" up
}
addr() { ns "$1" ip addr add "$3" dev "$2"; }
route() { ns "$1" ip route add default via "$2"; }
link pc eth0 office-gw lanpc
link pc2 eth0 office-gw lanpc2
ns office-gw ip link add lan0 type bridge
ns office-gw ip link set lanpc master lan0
ns office-gw ip link set lanpc2 master lan0
ns office-gw ip link set lan0 up
ns pc ip link set eth0 down
ns pc ip link set eth0 address 00:00:5e:00:53:21
ns pc ip link set eth0 up
ns pc2 ip link set eth0 down
ns pc2 ip link set eth0 address 00:00:5e:00:53:22
ns pc2 ip link set eth0 up
addr office-gw lan0 10.10.10.1/24
if [[ "$profile" != ch12 ]]; then addr pc eth0 10.10.10.21/24; route pc 10.10.10.1; fi
addr pc2 eth0 10.10.10.22/24; route pc2 10.10.10.1
link office-gw wan0 isp cust0
addr office-gw wan0 198.51.100.2/30
addr isp cust0 198.51.100.1/30
link isp web0 web eth0
addr isp web0 203.0.113.1/24
addr web eth0 203.0.113.10/24
route web 203.0.113.1
link isp home0 home eth0
addr isp home0 192.0.2.1/24
addr home eth0 192.0.2.77/24
route home 192.0.2.1
link office-gw bsn0 busan-gw hq0
addr office-gw bsn0 10.255.0.1/30
addr busan-gw hq0 10.255.0.2/30
link busan-gw lan0 pc-busan eth0
addr busan-gw lan0 10.20.10.1/24
addr pc-busan eth0 10.20.10.21/24
route pc-busan 10.20.10.1
ns office-gw ip link add srv0 type dummy
ns office-gw ip link set srv0 up
addr office-gw srv0 10.10.20.1/24
for r in office-gw isp busan-gw; do ns "$r" sysctl -q -w net.ipv4.ip_forward=1; done
route office-gw 198.51.100.1
ns isp ip route add 10.10.0.0/16 via 198.51.100.2
ns office-gw ip route add unreachable 10.0.0.0/8
if [[ "$profile" != ch14 ]]; then ns office-gw ip route add 10.20.0.0/16 via 10.255.0.2; route busan-gw 10.255.0.1; fi
if [[ "$profile" == ch03 || "$profile" == ch18 || "$profile" == ch19 || "$profile" == ch21 ]]; then
    ns office-gw tc qdisc add dev wan0 root netem delay 3ms rate 100mbit
    ns isp tc qdisc add dev cust0 root netem delay 3ms rate 100mbit
    ns isp tc qdisc add dev web0 root netem delay 5ms
    ns web tc qdisc add dev eth0 root netem delay 5ms
fi
trap - ERR
echo "Topology $profile ready. Use ip netns exec; clean up with topo.sh down."
