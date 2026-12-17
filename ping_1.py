from scapy.all import *


packet = IP(dst="www.facebook.com")/ICMP(id=90)

response = sr1(packet, verbose = False)
if packet[ICMP].id == response[ICMP].id:
    print("same")
else:
    print("not the same")
