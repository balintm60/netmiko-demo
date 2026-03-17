"""
Több parancs küldése egyszerre.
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

# Enable módba lépés, magasabb szintű parancsokhoz (ha nem kell, elhagyható)
router_connection.enable()

# A futtatni kívánt parancsok listája
list_of_commands = [
    "int s0/1/0",
    "ip add 10.0.0.1 255.255.255.0",
    "no sh"
]

# Parancsok kiküldése a routerre konfig módban
router_connection.send_config_set(list_of_commands)

# Bontjuk az SSH kapcsolatot
router_connection.disconnect()

print("Parancsok elküldve.")
