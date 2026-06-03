from scapy.all import sniff, IP, TCP, UDP
import pandas as pd
from datetime import datetime

class PacketCapture:
    def __init__(self):
        self.packets = []
    
    def process_packet(self, packet):
        """Look at each packet and write down important stuff"""
        packet_info = {
            'time': datetime.now(),
            'size': len(packet),
        }
        
        # If packet has IP address info
        if IP in packet:
            packet_info['source'] = packet[IP].src
            packet_info['destination'] = packet[IP].dst
            packet_info['protocol'] = 'IP'
        
        # If it's a TCP packet (like websites)
        if TCP in packet:
            packet_info['protocol'] = 'TCP'
            packet_info['port'] = packet[TCP].dport
        
        # If it's a UDP packet (like video calls)
        elif UDP in packet:
            packet_info['protocol'] = 'UDP'
            packet_info['port'] = packet[UDP].dport
        
        self.packets.append(packet_info)
        print(f" Caught packet: {packet_info['source']} → {packet_info['destination']} ({packet_info['protocol']})")
    
    def start_capture(self, count=100):
        """Start catching packets!"""
        print(f" tarting to catch {count} packets...")
        sniff(prn=self.process_packet, count=count)
        print(" Done catching!")
    
    def get_dataframe(self):
        """Turn our list into a pretty table"""
        return pd.DataFrame(self.packets)