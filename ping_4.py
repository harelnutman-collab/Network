from scapy.all import *
import sys


inp = sys.argv

packet = IP(dst = inp[1])/ICMP(id=(0, int(inp[2])-1))
ans, unans = sr(packet, verbose = False, timeout = 0.5)

print(f"Sending {str(inp[2])} packets to {str(inp[1])} Received {len(ans)} reply packets")