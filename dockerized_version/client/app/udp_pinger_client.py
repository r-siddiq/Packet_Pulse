import os
"""
File Name: udp_pinger_client.py
Author: Rahim Siddiq
Date: 09/14/2024
CST311 Programming Assignment 2
Description: UDP client script sends 10 pings to a server and receives response
"""

import socket
import time

HOST = os.getenv("HOST", "10.0.0.1")  # env override
PORT = int(os.getenv("PORT", "12345"))  # env override
TIMEOUT = 1.0  # Timeout in seconds

# Create a UDP socket
client_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
client_socket.settimeout(TIMEOUT)

# Variables to store RTTs and packet loss information
rtts = []
packets_lost = 0

def main():
    global packets_lost  # Since packets_lost is used outside the main function
    global rtts  # Since rtts is used outside the main function

    for i in range(1, 11):  # Send 10 pings
        message = "Ping{}".format(i)
        try:
            # Record the start time
            start_time = time.time()

            # Send the message to the server
            client_socket.sendto(message.encode('utf-8'), (HOST, PORT))

            # Receive the server's response
            data, server = client_socket.recvfrom(1024)

            # Record the end time and calculate RTT
            end_time = time.time()
            rtt = (end_time - start_time) * 1000  # Convert to milliseconds
            rtts.append(rtt)

            # Print the RTT for this ping
            print("Ping {}: rtt = {:.3f} ms".format(i, rtt))

        except socket.timeout:
            # Handle packet loss
            packets_lost += 1
            print("Ping {}: Request timed out".format(i))

    # Summary calculations for rtt values
    if rtts:
        min_rtt = min(rtts)
        max_rtt = max(rtts)
        avg_rtt = sum(rtts) / len(rtts)
    else:
        min_rtt = max_rtt = avg_rtt = 0

    # Divide lost packets by total packets and express as percentage
    packet_loss_rate = (packets_lost / 10.0) * 100

    # Print the summary match decimal precision in sample outputs
    print("\nSummary values:")
    print("min_rtt = {:.3f} ms".format(min_rtt))
    print("max_rtt = {:.3f} ms".format(max_rtt))
    print("avg_rtt = {:.3f} ms".format(avg_rtt))
    print("Packet loss: {:.2f}%".format(packet_loss_rate))

if __name__ == "__main__":
        main()