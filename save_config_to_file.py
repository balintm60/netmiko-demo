"""
Indítási konfiguráció lekérdezése és mentése "config.txt" állományba.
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

# Enable módba lépés, ha szükséges privilegizált szint (ha nem kell, elhagyható)
router_connection.enable()

# A router indítási konfigurációjának lekérdezése
startup_config = router_connection.send_command("show startup-config")

# A konfigurációs szöveg fájlba írása
with open("config.txt", "w") as file:
    file.write(startup_config)

# Bontjuk az SSH kapcsolatot
router_connection.disconnect()

print("Config lementve.")