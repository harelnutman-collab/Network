from scapy.all import *

packet = IP(dst="www.facebook.com")/ICMP(id=(90, 91))
ans, unans = sr(packet, timeout = 1, verbose = False)

for pack in ans:
    print(pack[1][ICMP].id)

