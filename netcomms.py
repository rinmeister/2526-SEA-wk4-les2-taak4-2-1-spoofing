#!/usr/bin/env python3

import configuraties as cnf

#definieer de zenden en ontvangen functies
def zenden():
    while True:
        try:
            print(">> ", end="")
            message = input()
            result = cnf.sock.sendto(message.encode(), (cnf.destIP, cnf.destPort))
        except KeyboardInterrupt:
            break
