from scapy.all import *
import sys


inp = sys.argv

packet = IP(dst = inp[1])/ICMP(id=(90,93))
ans, unans = sr(packet, verbose = False)

print(f"sending 4 packets to {str(inp[1])} Received {len(ans)}")