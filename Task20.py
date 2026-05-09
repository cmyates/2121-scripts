from netmiko import ConnectHandler

R2 = {
    'device_type': 'cisco_ios',
    'ip': '192.168.1.2',
    'username': 'admin',
    'password': 'pass123',
    'secret': 'cisco',
}

net_connect = ConnectHandler(**R2)
net_connect.enable()

config_commands = [
     'hostname Router2',
     'interface loopback 20',
     'ip address 172.16.1.1 255.255.255.0',
     'description cmyates task20 loopback',
     
]
          
sendConfig = net_connect.send_config_set(config_commands)
print(sendConfig)

verify = net_connect.send_command('show running-config | i hostname')
print(verify)

net_connect.disconnect()
