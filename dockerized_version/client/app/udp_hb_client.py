import os
'''
Title: udp_hb_client.py
Author: Arielle Lauper
Description: UDP client that sends a heartbeat messages to the server every 3 seconds for 10 heartbeats.
ref: https://stackoverflow.com/questions/415511/how-do-i-get-the-current-time-in-python
     https://stackoverflow.com/questions/510348/how-do-i-make-a-time-delay
'''

from socket import socket, AF_INET, SOCK_DGRAM
import time
import datetime
import random

HOST = os.getenv("HOST", "10.0.0.1")  # env override
PORT = int(os.getenv("PORT", "12346"))  # env override

# create UDP socket object
with socket(AF_INET, SOCK_DGRAM) as s:
    packet_loss = set(random.sample(range(1, 11), 3))  # select 3 random packets to be lost (1 through 10)
    for sequence in range(1, 11):                      # send 10 heartbeat messages
        message = str(sequence) + "," + datetime.datetime.now().strftime("%H:%M:%S")  # heart beat sequence number and timestamp to be sent
        print(message)
        if sequence in packet_loss:                    # don't send if packet is one of the selected 30% simulated loss
            print("LOST\n")
        else:
            byte_msg = message.encode('utf-8')         # convert message to bytes
            s.sendto(byte_msg, (HOST, PORT))           # send message to server
            print("SENT\n")
        time.sleep(3)                                  # wait 3 seconds between heartbeats sent