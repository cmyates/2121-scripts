from netmiko import ConnectHandler
R2 = {
    'device_type': 'cisco_ios',
    'ip': '192.168.1.2',
    'username': 'admin',
    'password': 'pass123',
    'secret': 'cisco',
}

net_connect_R2 = ConnectHandler(**R2)
net_connect_R2.enable()

config_commands_R2 = [
     'hostname Router2',
     'int loopback 1',
     'ip add 10.1.1.2 255.255.255.0',
     'description cmyates loopback on R2',
]

sendConfig_R2 = net_connect_R2.send_config_set(config_commands_R2)
print(sendConfig_R2)

verify_R2 = net_connect_R2.send_command('show running-config | hostname')
print(verify_R2)
 

    
net_connect.disconnect()  
    		
