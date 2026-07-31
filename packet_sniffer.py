from scapy.all import sniff, IP, TCP, UDP, ICMP, wrpcap

print("===================================")
print("       NETWORK PACKET SNIFFER")
print("===================================")

print("\nChoose a protocol:")
print("1. All packets")
print("2. TCP only")
print("3. UDP only")
print("4. ICMP only")

choice = input("\nEnter your choice: ")

if choice == "1":
    selected_protocol = "ALL"
elif choice == "2":
    selected_protocol = "TCP"
elif choice == "3":
    selected_protocol = "UDP"
elif choice == "4":
    selected_protocol = "ICMP"
else:
    print("Invalid choice")
    exit()

print("\nPacket sniffer is running...")
print("Selected protocol:", selected_protocol)
print("Press Ctrl+C to stop.\n")

captured_packets = []

tcp_count = 0
udp_count = 0
icmp_count = 0
other_count = 0


def packet_callback(packet):

    global tcp_count
    global udp_count
    global icmp_count
    global other_count

    if IP not in packet:
        return

    if TCP in packet:
        protocol = "TCP"
        source_port = packet[TCP].sport
        destination_port = packet[TCP].dport

    elif UDP in packet:
        protocol = "UDP"
        source_port = packet[UDP].sport
        destination_port = packet[UDP].dport

    elif ICMP in packet:
        protocol = "ICMP"
        source_port = "N/A"
        destination_port = "N/A"

    else:
        protocol = "Other"
        source_port = "N/A"
        destination_port = "N/A"

    if selected_protocol != "ALL" and protocol != selected_protocol:
        return

    captured_packets.append(packet)

    if protocol == "TCP":
        tcp_count += 1
    elif protocol == "UDP":
        udp_count += 1
    elif protocol == "ICMP":
        icmp_count += 1
    else:
        other_count += 1

    print("-----------------------------------")
    print("Source IP       :", packet[IP].src)
    print("Destination IP  :", packet[IP].dst)
    print("Protocol        :", protocol)
    print("Source Port     :", source_port)
    print("Destination Port:", destination_port)
    print("Packet Size     :", len(packet), "bytes")


try:

    sniff(prn=packet_callback)

except KeyboardInterrupt:

    print("\nStopping packet sniffer...")

finally:

    print("\nSaving captured packets...")

    if len(captured_packets) > 0:

        wrpcap("captured_packets.pcap", captured_packets)

        print("SUCCESS!")
        print("Packets saved to: captured_packets.pcap")
        print("Total packets saved:", len(captured_packets))

    else:

        print("No packets were captured.")

    print("\n===================================")
    print("       PACKET STATISTICS")
    print("===================================")
    print("TCP Packets   :", tcp_count)
    print("UDP Packets   :", udp_count)
    print("ICMP Packets  :", icmp_count)
    print("Other Packets :", other_count)
    print("===================================")