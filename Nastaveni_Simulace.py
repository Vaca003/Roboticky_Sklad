# Import
from Roboticky_Sklad import Regal, Robot

# --- NASTAVENÍ SIMULACE ---
def setup_simulace():

    # 1. Inicializace regálů ve skladu (stav skladu se mezi jednotlivými objednávkami zachovává)
    # Logika pro regály: ("název regálu", pozice, "název uloženého dílu", počet dílů)
    skladove_regaly = [
        Regal("Regál A1", 2, "Šroub M4", 4),
        Regal("Regál A2", 2, "Šroub M4", 10),
        Regal("Regál B1", 4, "Matice M4", 15),
        Regal("Regál C1", 6, "Víko", 2),
    ]

    # 2. Inicializace nabídky dostupných produktů ve skladu
    # Logika pro produkty: ["název typu dílu 1", "název typu dílu 2", ...]
    dostupne_produkty = ["Šroub M4", "Matice M4", "Víko"]

    # 3. Inicializace robota
    robot = Robot("Robot-01")

    return skladove_regaly, dostupne_produkty, robot