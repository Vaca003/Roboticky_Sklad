from Roboticky_Sklad import Regal, PolozkaObjednavky, Robot


def spust_testy():
    # TEST 1: Ověření odběru dílů z regálu (včetně limitu dostupného množství)
    regal = Regal("Testovací regál", 3, "Šroub M4", 5)
    odebrano = regal.odeber_dil(8)  # Požadujeme více, než je skladem
    assert odebrano == 5 and regal.pocet == 0, "Chyba v Testu 1: Regál nevydal správný počet kusů."

    # TEST 2: Ověření aktualizace stavu položky objednávky
    polozka = PolozkaObjednavky("Matice M4", 10)
    polozka.pridej_kusy(4)
    assert polozka.stav == "nesplněno" and polozka.zbyva_kusy() == 6, "Chyba v Testu 2a: Nesprávný mezistav položky."
    polozka.pridej_kusy(6)
    assert polozka.stav == "splněno" and polozka.zbyva_kusy() == 0, "Chyba v Testu 2b: Položka se neoznačila jako splněná."

    # TEST 3: Ověření kompletního zpracování objednávky robotem z více regálů
    regaly = [
        Regal("Regál A1", 2, "Šroub M4", 3),
        Regal("Regál A2", 5, "Šroub M4", 7),
    ]
    objednavka = [PolozkaObjednavky("Šroub M4", 6)]
    robot = Robot("TestBot")

    robot.zpracuj_objednavku(objednavka, regaly)

    assert (
        objednavka[0].stav == "splněno"
        and regaly[0].pocet == 0
        and regaly[1].pocet == 4
        and robot.aktualni_pozice == 0
    ), "Chyba v Testu 3: Robot nesprávně zpracoval objednávku nebo se nevrátil na výdej."

    print("\nVšechny 3 assert testy proběhly úspěšně!")


if __name__ == "__main__":
    spust_testy()