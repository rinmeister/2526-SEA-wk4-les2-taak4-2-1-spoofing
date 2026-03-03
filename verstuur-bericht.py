#!/usr/bin/env python3

import configuraties as cnf
import netcomms as net
import os

#Start de socket en voer de zenden functie uit.
def main():
    cnf.sock.bind((cnf.ip_addr, cnf.udp_port))
    os.system('clear')
    print(f"Server luistert op {cnf.ip_addr}:{cnf.udp_port}")
    print(f"Chat Applicatie van {cnf.naam} gestart")
    net.zenden()

if __name__ == "__main__":
    main()

