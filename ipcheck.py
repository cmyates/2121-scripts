import os

ip = input('Enter IP Address: ')

os.system('ping -c 3 ' + ip)
