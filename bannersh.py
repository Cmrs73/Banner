#! /usr/bin/python3
import socket

Ports=[21,22,23,25,53,80,110,111,135,139,143,443,445,993,995,1723,3306,3389,5900,8080]
for Port in Ports:
    s = socket.socket()
    print("This is a banner for port")
    print(Port)
    s.connect(("192.168.1.101",Port))
    answer=s.recv(1024)
    print(answer)
    s.close()