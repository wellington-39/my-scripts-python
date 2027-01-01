import netmiko
from netmiko import ConnectHandler
from getpass import getpass

username = input("Username: ")
password = getpass("Password: ")

ios_sw2 = {
        'device_type': 'cisco_ios',
        'ip': '10.10.100.2',
        'username': username,
        'password': password,
}

ios_sw_access = {
        'device_type': 'cisco_ios',
        'ip': '10.10.100.4',
        'username': username,
        'password': password,
}

with open ('basic_config.txt') as f:
        lines = f.read().splitlines()
print(lines)

all_devices = [ios_sw2, ios_sw_access]

for devices in all_devices:
        net_connect = ConnectHandler(**devices)
        output = net_connect.send_config_set(lines)
        print(output)
