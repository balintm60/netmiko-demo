"""
A "config.txt" állományban található konfigurációs parancsok elküldése a routerre.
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

# Enable módba lépés, ha a konfigurációs parancsokhoz szükséges privilegizált szint (ha nem kell, elhagyható)
router_connection.enable()

# A konfigurációs parancsokat tartalmazó fájl beolvasása listába
with open("config.txt", "r") as file:
    list_of_commands = file.readlines()

# Parancsok kiküldése a routerre konfig módban
router_connection.send_config_set(list_of_commands)

# Bontjuk az SSH kapcsolatot
router_connection.disconnect()

print("Config elküldve.")
