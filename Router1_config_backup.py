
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
cfg = net_connect.send_config_set(['hostname Router1'])

# Disconnect 
net_connect.disconnect()
