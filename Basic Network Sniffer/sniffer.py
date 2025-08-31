# sniffer.py
from scapy.all import sniff, IP, TCP, UDP

def packet_callback(packet):
    # Check if the packet has an IP layer
    if IP in packet:
        ip_src = packet[IP].src
        ip_dst = packet[IP].dst
        protocol = "OTHER"
        
        if TCP in packet:
            protocol = "TCP"
        elif UDP in packet:
            protocol = "UDP"

        print(f"[+] Source: {ip_src} --> Destination: {ip_dst} | Protocol: {protocol}")

        # Show payload if available
        if packet.haslayer(TCP) or packet.haslayer(UDP):
            payload = bytes(packet[IP].payload)
            if payload:
                print(f"    Payload: {payload[:50]}...")  # print first 50 bytes

# Start sniffing packets
print("Starting packet sniffer... Press Ctrl+C to stop.")
sniff(prn=packet_callback, store=False)