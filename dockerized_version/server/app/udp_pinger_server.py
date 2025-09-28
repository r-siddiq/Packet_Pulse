import os
"""
File Name: udp_pinger_server.py
Author: Rahim Siddiq
Date: 09/14/2024
CST311 Programming Assignment 2
Description: This server program listens for incoming UDP pings and When a packet comes in, the server
             will decide to respond based on the implemented packet loss simulation condition.
"""
# We will need the following module to generate
# randomized lost packets

import random
from socket import socket, AF_INET, SOCK_DGRAM

# Create a UDP socket. Be sure to use SOCK_DGRAM since we are working with UDP packets
HOST = os.getenv("HOST", "0.0.0.0")  # bind all interfaces by default  # env override
PORT = int(os.getenv("PORT", "12345"))  # env override
server_socket = socket(AF_INET, SOCK_DGRAM)

# Assign IP address and port number to socket
server_address = (HOST, PORT)
server_socket.bind(server_address)

# Initialize a variable to count the number of pings
ping_count = 0

def main():
    global ping_count  # Using global since variable declared outside function
    packet_loss = set()  # Variable for packet_loss
    rand_list = [0] * 10  # Array for random numbers initialized to 0 set to hold 10 elements
    print('Server listening on {}:{}'.format(HOST, PORT))

  # Start an infinite loop
    while True:
        # Count the pings received using the previously initialized variable
        ping_count += 1
        # Generate a random number between 1 and 10 (inclusive)
        rand = random.randint(1, 10)
        # Append random numbers to rand_list in sync with ping count
        rand_list[(ping_count - 1) % 10] = rand
        # Receive the client packet along with the address it is coming from
        data, client_address = server_socket.recvfrom(1024)

        # If conditions for packet loss simulation are met, THEN consider the packet lost and do not respond
        # Every 10 packets, select 4 packets (excluding the first) to drop
        if ping_count % 10 == 1:  # At the start of a new cycle
            packet_loss = set(random.sample(range(2, len(rand_list)), 4))  # Select 4 indices 2 to 10 randomly to ignore

        #  If ping_count matches with indices in ignore set, drop packet and restart loop
        if (ping_count % 10) in packet_loss:
            continue  # No response, loop skips to next iteration
        # Otherwise, the server responds
        server_socket.sendto(data, client_address)

if __name__ == "__main__":
        main()

# The server sits in an infinite loop listening for incoming UDP packets. 
# When a packet comes in, the server will decide to respond based on the implemented packet loss simulation condition.