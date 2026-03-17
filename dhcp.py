"""
Példa: DHCP konfigurációs parancsok elküldése a routerre.
"""
from netmiko import ConnectHandler

# Router adatai
router = {
    "device_type": "cisco_ios",
    "host": "192.168.1.1",
    "username": "admin",
    "password": "cisco",
}

# Csatlakozás a router-hez (SSH)
router_connection = ConnectHandler(**router)
router_connection.enable()

# A DHCP konfigurációs parancsok listája
list_of_commands = [
    "ip dhcp excluded-address 192.168.1.1 192.168.1.9",
    "ip dhcp excluded-address 192.168.1.1 192.168.1.9",
    "ip dhcp pool LAN",
    "network 192.168.1.0 255.255.255.0",
    "default-router 192.168.1.1",
    "dns-server 8.8.8.8"
]

# Parancsok kiküldése a routerre konfig módban
router_connection.send_config_set(list_of_commands)

# Bontjuk az SSH kapcsolatot
router_connection.disconnect()

print("DHCP konfiguráció elküldve.")