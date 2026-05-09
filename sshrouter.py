from netmiko import ConnectHandler

# Router 1 deice dictionary

R1 = {
    'device_type': 'cisco_ios',
    'ip': '192.168.1.1',
    'username': 'admin',
    'password': 'pass123',
    'secret': 'pass123'    
}

# Next establish the SSH connection 
net_connect = ConnectHandler(**R1)
net_connect.enable()

# Get hostname
hostname = net_connect.send_command('show running-config | i hostname')
hostname = hostname.split()[-1]
output = net_connect.send_command('show running-config')

# Create filename
filename = f"{hostname}_config_backup.txt"

# Write to file
with open(filename, "w") as file:
	file.write(output)
	
# Confirmation message
print(f"{hostname} configuration is saved to {filename}")
	


# Change hostname
cfg = net_connect.send_config_set(['hostname R1'])

# Verify hostname
verify = net_connect.send_command('show running-config | i hostname')
print(verify)

# Configure loopback interface
config_commands = [
    'int loopback 1',
    'ip add 10.1.1.1 255.255.255.0',
    'description cmyates loopback'
]
    
sendConfig = net_connect.send_config_set(config_commands)
print("{}\n".format(sendConfig))

 # Disconnect 
net_connect.disconnect()






	

R2 = {
    'device_type': 'cisco_ios',
    'ip': '192.168.1.2',
    'username': 'admin',
    'password': 'pass123',
    'secret': 'cisco'
}


net_connect_R2 = ConnectHandler(**R2)
net_connect_R2.enable()

config_commands_R2 = [
     'hostname Router2',
     'int loopback 1',
     'ip add 10.1.1.2 255.255.255.0',
     'description cmyates loopback on R2'
]

sendConfig_R2 = net_connect_R2.send_config_set(config_commands_R2)
print(sendConfig_R2)

verify_R2 = net_connect_R2.send_command('show running-config | hostname')
print(verify_R2)
 

    
net_connect.disconnect()  
