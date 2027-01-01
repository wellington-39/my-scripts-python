import netmiko
from netmiko import ConnectHandler
from getpass import getpass

username = input("Username: ")
password = getpass("Password: ")


iosv_12 = {
        'device_type': 'cisco_ios',
        'ip': '10.10.100.4',
        'username': username,
        'password': password,
}

net_connect = ConnectHandler(**iosv_12)

output = net_connect.send_command('show ip int brief')
print(output)

config_commands = ['int loop 0', 'ip address 1.1.1.1 255.255.255.0']
output = net_connect.send_config_set(config_commands)
print(output)

for n in range (2,20):
    print(f"Configurando VLAN {n}")
    config_commands = [f'vlan {n}', f'name Python_VLAN_{n}']
    output = net_connect.send_config_set(config_commands)
    print(output)
	
net_connect.disconnect()
