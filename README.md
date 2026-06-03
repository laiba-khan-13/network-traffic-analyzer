# Network Traffic Analyzer

Hey! This is my first Python project — a simple network traffic analyzer I built while learning about cybersecurity and networking.

## What It Actually Does

I made this tool to watch the "mail" going through my computer's network. It catches tiny data packets and tells me:
- Where they're coming from
- Where they're going  
- What type they are (TCP, UDP, etc.)
- How big they are
  

Then it draws some pretty charts so I can actually see what's happening instead of just reading boring numbers!

## 📸 Screenshots

### Pie Chart — Protocol Distribution
![Pie chart showing TCP vs UDP](protocol_chart.png)

### Bar Chart — Top IP Addresses
![Bar chart showing most active computers](top_talkers.png)

## How to Run It

1. Make sure you have Python installed
2. Install the stuff I used:
   ```bash
   pip install scapy pandas matplotlib
