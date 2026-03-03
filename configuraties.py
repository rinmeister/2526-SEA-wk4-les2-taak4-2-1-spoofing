#!/usr/bin/env python3

import os
import socket

#definieer de source variabelen
ip_addr = "127.0.0.1"
udp_port = 6666
#definieer de destination variabelen
destIP = "127.0.0.1"
destPort = 6666
    
#maak en bind de socket
sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

#personaliseer de chat
naam = os.environ.get("USER")
