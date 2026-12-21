from scapy.all import *
import time
import sys

start = 1
server = sys.argv[1]

ending_p = IP(dst = server)/ICMP()
ending_response = sr1(ending_p, timeout = 2, verbose = False)


ip_response = ""

while not  ip_response == ending_response[IP].src and start <= 30: #the max routers is 30

    p2 = IP(ttl = start, dst = server) / ICMP()
    start_time = time.time()
    response = sr1(p2, timeout=2, verbose = False)
    end_time = time.time()
    length = end_time - start_time
    print(f"router {start} ip is {str(response[IP].src)} its took {str(length)} seconds")
    start += 1
    ip_response = response[IP].src
