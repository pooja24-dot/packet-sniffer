\# Network Packet Sniffer Using Python and Scapy



\## 1. Project Overview



This project is a network packet sniffer developed using Python and Scapy.



The program captures network packets and displays important information such as:



\* Source IP address

\* Destination IP address

\* Protocol

\* Source port

\* Destination port

\* Packet size



The program supports TCP, UDP, and ICMP packet filtering. It also calculates packet statistics and saves captured packets in PCAP format for analysis using Wireshark.



\## 2. Project Objective



The main objective of this project is to understand how network packets travel through a network and how cybersecurity professionals can capture and analyze network traffic.



\## 3. Technologies Used



\* Python

\* Scapy

\* Npcap

\* Wireshark

\* Windows

\* GitHub



\## 4. Features



\### Protocol Selection



The program provides four options:



1\. All packets

2\. TCP only

3\. UDP only

4\. ICMP only



\### Packet Information



The program displays:



\* Source IP

\* Destination IP

\* Protocol

\* Source port

\* Destination port

\* Packet size



\### Packet Statistics



The program counts:



\* TCP packets

\* UDP packets

\* ICMP packets

\* Other packets



\### PCAP Export



Captured packets are saved automatically as:



```text

captured\_packets.pcap

```



The PCAP file can then be opened in Wireshark.



\## 5. Project Structure



```text

packet\_sniffer project/

│

├── packet\_sniffer.py

├── packet\_sniffer\_backup.py

├── captured\_packets.pcap

└── README.md

```



\## 6. Installation



\### Install Python



Check Python:



```cmd

py --version

```



\### Install Scapy



```cmd

py -m pip install scapy

```



\### Install Npcap



Npcap is required on Windows for Scapy to capture network packets.



\### Install Wireshark



Wireshark is used to analyze the captured PCAP file.



\## 7. How to Run



Open CMD and go to the project folder:



```cmd

cd "C:\\Users\\gokul\\OneDrive\\Desktop\\packet\_sniffer project"

```



Run the program:



```cmd

py packet\_sniffer.py

```



The program displays:



```text

1\. All packets

2\. TCP only

3\. UDP only

4\. ICMP only

```



Enter your choice.



For example:



```text

Enter your choice: 3

```



This starts UDP packet capture.



\## 8. Example Output



```text

\-----------------------------------

Source IP       : 192.168.29.46

Destination IP  : 239.255.255.250

Protocol        : UDP

Source Port     : 61631

Destination Port: 1900

Packet Size     : 167 bytes

```



\## 9. Packet Statistics Example



```text

===================================

&#x20;      PACKET STATISTICS

===================================

TCP Packets   : 0

UDP Packets   : 3

ICMP Packets  : 0

Other Packets : 0

===================================

```



\## 10. Wireshark Analysis



The generated PCAP file can be opened using Wireshark.



The captured packets can be analyzed using Wireshark display filters.



\### TCP filter



```text

tcp

```



\### UDP filter



```text

udp

```



\### ICMP filter



```text

icmp

```



Wireshark can display packet layers such as:



```text

Ethernet

&#x20;   ↓

IP

&#x20;   ↓

TCP / UDP / ICMP

```



\## 11. Networking Concepts Learned



This project helped demonstrate:



\* Network packet capture

\* TCP/IP

\* TCP

\* UDP

\* ICMP

\* IP addresses

\* Port numbers

\* Packet size

\* Network traffic analysis

\* PCAP files

\* Wireshark

\* Scapy

\* Npcap

\* Protocol filtering



\## 12. Security and Ethical Use



This tool should only be used on networks and devices that you own or have explicit permission to monitor.



Do not use this project to capture private network traffic, credentials, or other people's data without authorization.



\## 13. Future Improvements



Future versions could include:



\* Real-time packet filtering

\* Packet search

\* CSV report generation

\* Graphical user interface

\* Suspicious traffic detection

\* Port-based analysis

\* Traffic visualization

\* Alert system

\* Network anomaly detection



\## 14. Conclusion



This project demonstrates how Python and Scapy can be used to capture and analyze network packets.



The project combines packet capture, protocol filtering, packet statistics, PCAP file generation, and Wireshark analysis to provide a practical introduction to network security and traffic analysis.



