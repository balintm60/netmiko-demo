# Netmiko modul – Cisco router példák
Ez a projekt bemutatja, hogyan lehet Python-ból a Netmiko modul segítségével Cisco routert automatizáltan konfigurálni.

## Fájlok leírása
- **save_config_to_file.py** – A router indítási konfigurációjának lekérdezése és mentése fájlba.
- **load_config.py** – Konfigurációs parancsok betöltése fájlból és elküldése a routerre.
- **multiple_command.py** – Több konfigurációs parancs küldése egyszerre.
- **dhcp.py** – Példa DHCP konfiguráció beállítására a routeren.

## Előfeltétel
- A routeren engedélyezni kell az SSH-t és a megfelelő jogosultságokat.

## Használat VS Code alatt
1. Nyisd meg a mappát a VS Code-ban.
2. Nyiss meg egy .py fájlt.
3. Hozz létre egy venv-et. A VS Code alján a státusz sorban válaszd a "Select Interpreter" lehetőséget, azon belül pedig a "Create Virtual Environtment" opciót.
4. A VS Code automatikusan létrehozza és aktiválja a virtuális környezetet.
5. Nyiss egy terminált (View/Terminal).
6. Telepítsd a netmiko modult:
   ```sh
   pip install netmiko
   ```
7. Kész. Futtahatod a kódokat.

## Megjegyzés
- A példák oktatási célt szolgálnak, ezért a lehető legegyszerűbben mutatják be a megoldást.
- Éles környezetben érdemes pl. hibakezeléssel is ellátni.
