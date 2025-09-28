import os
"""
Title: udp_hb_server.py
Author: Victor Gomez
Description: UDP server script that listens for heartbeat messages from the client
and writes a report of received messages and missing heartbeats to a file.
"""

import socket

# Create a UDP socket
server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Bind the socket to the server's address and port
server_socket.bind(('0.0.0.0', 12346))  # Bind to all available interfaces

print("Server is listening for heartbeats...")

# Track the expected sequence number
expected_seq = 1

# Open the report file for writing
with open('server_hb_report_10.0.0.2.txt', 'w') as report_file:  
    while expected_seq <= 10:  # Expecting 10 heartbeats
        try:
            # Set a timeout of 4 seconds to detect missing heartbeats
            server_socket.settimeout(4)

            # Wait for a heartbeat message from the client
            message, client_address = server_socket.recvfrom(1024)
            seq_num, timestamp = message.decode().split(',')
            seq_num = int(seq_num)

            # Log any missing heartbeats in sequence order
            while expected_seq < seq_num:
                report_file.write(f"HB {expected_seq}: Missing UDP heartbeat\n")
                print(f"HB {expected_seq}: Missing UDP heartbeat")
                expected_seq += 1

            # Log the received heartbeat message in the expected format
            report_file.write(f"HB {seq_num}: Messages received: sequence {seq_num}, time {timestamp}\n")
            print(f"HB {seq_num}: Messages received: sequence {seq_num}, time {timestamp}")
            expected_seq += 1

        except socket.timeout:
            # Log missing heartbeats if no message was received during the timeout
            report_file.write(f"HB {expected_seq}: Missing UDP heartbeat\n")
            print(f"HB {expected_seq}: Missing UDP heartbeat")
            expected_seq += 1

server_socket.close()