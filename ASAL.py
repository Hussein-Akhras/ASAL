#Libraries 
import logging
import socket
import paramiko

from logging.handlers import RotatingFileHandler

#Constants
logging_format = logging.Formatter(
    fmt='%(asctime)s | %(levelname)-8s | %(name)s | %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

#Loggers & Logging Files

funnel_logger = logging.getLogger('FunnelLogger')
funnel_logger.setLevel(logging.INFO)
funnel_handeler = RotatingFileHandler('databank.log', maxBytes= 2000 , backupCount=5)
funnel_handeler.setFormatter(logging_format)
funnel_handeler.addHandler(funnel_handeler)


creds_logger = logging.getLogger('CredsLogger')
creds_logger.setLevel(logging.INFO)
creds_handeler = RotatingFileHandler('cmd_databank.log', maxBytes= 2000 , backupCount=5)
creds_handeler.setFormatter(logging_format)
creds_handeler.addHandler(creds_handeler)


#Emulated shell

def emulated_shell(channel, cip):
    channel.send(b'HoneyPotshell$')    #change this to something not so obvious lmao
    command = b""

    while True :
        char = channel.recv(1)
        channel.send(char)

        if not char :
            channel.close()

        command = command +char

        if char == b'\r' :
            if command.strip() == b'exit':
                response = b'\n Goodbye!\n'
                channel.close()

            elif command.strip() == b'pwd' :
                response = b"\n" b"\\usr\\local" + b'\r\n'

            elif command.strip() == b'whoami' :
                response = b"\n" + b"jessica" + b'\r\n'

            elif command.strip() == b'ls' :
                response = b"\n" + b"shadow.copy.txt" + b'\r\n'

            elif command.strip() == b'cat shadow.copy.txt':
                response = b"\n" + (
                    b'root:$6$476kNKtXC.E31E/T$jMILt7WHc0UJHVJpxW8DN7I2iTxKsx9/paXUONS2nEwrNnqJ1gEUbRVCjyko03VW0xtBXQSETwxaPtrnlI/As/:20751:0:99999:7:::\r\n'
                    b'daemon:*:20698:0:99999:7:::\r\n'
                    b'bin:*:20698:0:99999:7:::\r\n'
                    b'sys:*:20698:0:99999:7:::\r\n'
                    b'www-data:*:20698:0:99999:7:::\r\n'
                    b'sshd:!:20698::::::\r\n'
                    b'frank:$6$pJ27pHU/Y85Hnc1o$gAQIgT1l9ccFM8XDhom37hjJq/XRg5CNfTasSyQiFXfCvmr937Y160lzQNvDroDLPsD2uwqLFlHuDw7Ru1lxc1:20764:0:99999:7:::\r\n'
                    b'jessica:$6$BcfZOGhGL0EkwD2J$rrS0zgpoF2/SAtUuvTbDK0OhhODYqZI1nbHqZzCdVdrjz6i4x6zzKcFCs8MAPMB2Z9Xtzkimtrt.8TMt4sqKZ/:20789:0:90:7:::'
                ) + b'\r\n'

            else:
                response = b"Permission denied" +  b'\r\n'

        channel.send('response')
        channel.send(b'jessica$')
        command= b""




        
                





# SSH Server and sockets

# SSH-Bases Honeypots