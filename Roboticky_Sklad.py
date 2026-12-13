class Regal:
    # Reprezentuje jeden regál ve skladu s konečným počtem dílů

    def __init__(self, nazev, pozice, dil, pocet):
        self.nazev = nazev
        self.pozice = pozice  # Souřadnice regálu pro simulaci pohybu robota
        self.dil = dil
        self.pocet = pocet

    def odeber_dil(self, pozadovany_pocet):
        # Odebere požadovaný počet kusů z regálu, maximálně však tolik, kolik je skladem
        # Zároveň vrací reálně odebraný počet kusů
        
        if self.pocet < pozadovany_pocet:
            odebrano = self.pocet
        else:
            odebrano = pozadovany_pocet

        self.pocet -= odebrano
        return odebrano


class PolozkaObjednavky:
    # Reprezentuje jednu položku v zásilce a sleduje stav jejího splnění

    def __init__(self, dil, pozadovany_pocet):
        self.dil = dil
        self.pozadovany_pocet = pozadovany_pocet
        self.ziskany_pocet = 0
        self.stav = "nesplněno"

    def pridej_kusy(self, pocet):
        # Aktualizuje počet sesbíraných kusů a případně změní stav na "splněno"
        
        self.ziskany_pocet += pocet
        if self.ziskany_pocet >= self.pozadovany_pocet:
            self.stav = "splněno"

    def zbyva_kusy(self):
        # Vrací, kolik kusů této položky ještě chybí do splnění
        
        rozdil = self.pozadovany_pocet - self.ziskany_pocet
        if rozdil < 0:
            return 0
        return rozdil


class Robot:
    # Simuluje skladového robota, který se pohybuje mezi regály a výdejním pultem

    def __init__(self, jmeno):
        self.jmeno = jmeno
        self.aktualni_pozice = 0  # Pozice 0 představuje výdejní pult (výchozí bod)

    def presun_se(self, cilova_pozice, nazev_cile):
        # Simuluje fyzický pohyb robota na základě rozdílu hodnot pozic

        vzdalenost = abs(cilova_pozice - self.aktualni_pozice)
        if vzdalenost > 0:
            print(
                f"[{self.jmeno}] se přesouvá k: {nazev_cile} "
                f"(pozice {self.aktualni_pozice} -> {cilova_pozice}, vzdálenost: {vzdalenost} m)..."
            )
            self.aktualni_pozice = cilova_pozice
    
    def zpracuj_objednavku(self, objednavka, regaly):
        # Projde všechny položky objednávky, pokusí se je sesbírat a přemístit je na výdejní pult
        print(f"\n=== {self.jmeno} zahajuje zpracování objednávky ===\n")

        for polozka in objednavka:
            print(f"-> Hledám dil: '{polozka.dil}' (požadováno: {polozka.pozadovany_pocet} ks)")

            # Prohledávání regálů, dokud není položka splněna nebo nedojdou regály
            for regal in regaly:
                if polozka.stav == "splněno":
                    break

                if regal.dil == polozka.dil and regal.pocet > 0:
                    # 1. krok: Robot dojede k regálu
                    self.presun_se(regal.pozice, regal.nazev)

                    # 2. krok: Robot odebere potřebné množství
                    chybi = polozka.zbyva_kusy()
                    odebrano = regal.odeber_dil(chybi)
                    polozka.pridej_kusy(odebrano)

                    print(
                        f"   [LOG] Odebráno {odebrano} ks '{polozka.dil}' z {regal.nazev}. "
                        f"V regálu zbývá: {regal.pocet} ks."
                    )

                    # 3. krok: Robot odveze díly zpět na výdejní pult (pozice 0)
                    self.presun_se(0, "Výdejní pult")
                    print(
                        f"   [LOG] Umístěno na výdejní pult. Stav položky '{polozka.dil}': "
                        f"{polozka.ziskany_pocet}/{polozka.pozadovany_pocet} ks ({polozka.stav})."
                    )

            # Upozornění, pokud ve skladu nebyl dostatek kusů
            if polozka.stav == "nesplněno":
                print(
                    f"   [CHYBA] Nedostatek zásob pro '{polozka.dil}'! "
                    f"Chybí ještě {polozka.zbyva_kusy()} ks."
                )
            print("-" * 60)

        self._vypis_zaverecny_report(objednavka, regaly)

    def _vypis_zaverecny_report(self, objednavka, regaly):
        # Vypíše souhrnný výsledek celé objednávky a konečný stav skladu
        print("\n=== ZÁVĚREČNÝ REPORT OBJEDNÁVKY ===")
        vse_splneno = True

        for p in objednavka:
            print(f"- {p.dil}: {p.ziskany_pocet}/{p.pozadovany_pocet} ks -> Stav: {p.stav}")
            if p.stav != "splněno":
                vse_splneno = False

        print("\nZKOMPLETOVÁNÍ OBJEDNÁVKY:")
        if vse_splneno:
            print("ÚSPĚCH: Celou objednávku se podařilo kompletně sestavit.")
        else:
            print("NEÚSPĚCH: Objednávka je nekompletní z důvodu nedostatku dílů ve skladu.")

        print("\nKONEČNÝ STAV REGÁLŮ VE SKLADU:")
        for r in regaly:
            print(f"- {r.nazev} ({r.dil}): zbývá {r.pocet} ks")


def nacti_objednavku(produkty):
    # Dotáže se uživatele na počet kusů pro každý produkt
    objednavka = []
    print("\n=== ZADÁNÍ OBJEDNÁVKY ===")
    print("Zadejte požadovaný počet kusů pro každý produkt (0 = neobjednávat):\n")

    for nazev in produkty:
        while True:
            try:
                pocet = int(input(f"Počet kusů pro '{nazev}': "))
                if pocet < 0:
                    print("Chyba: Zadejte nezáporné číslo.")
                else:
                    if pocet > 0:
                        objednavka.append(PolozkaObjednavky(nazev, pocet))
                    break
            except ValueError:
                print("Chyba: Zadejte prosím platné celé číslo.")

    return objednavka

# --- NASTAVENÍ SIMULACE ---

# Podmínka pro spuštění při přímém spuštění souboru, ne při testu
if __name__ == "__main__":

    # 1. Inicializace regálů ve skladu (stav skladu se mezi jedotlivými objednávkami zachovává)
    skladove_regaly = [
        Regal("Regál A1", 2, "Šroub M4", 4),
        Regal("Regál A2", 2, "Šroub M4", 10),
        Regal("Regál B1", 4, "Matice M4", 15),
        Regal("Regál C1", 6, "Víko", 2),
    ]

    # 2. Inicializace robota
    dostupne_produkty = ["Šroub M4", "Matice M4", "Víko"]
    robot = Robot("Robot-01")

    # 3. Hlavní smyčka umožňující zadávat další objednávky po dokončení předchozí
    pokracovat = "a"
    while pokracovat == "a" or pokracovat == "A":
        uzivatelska_objednavka = nacti_objednavku(dostupne_produkty)

        # 4. Spuštění robota
        if len(uzivatelska_objednavka) > 0:
            robot.zpracuj_objednavku(uzivatelska_objednavka, skladove_regaly)
        else:
            print("\nObjednávka je prázdná. Robot zůstává u výdejního pultu.")
        
        # 5. Dotaz na vytvoření další objednávky
        pokracovat = input("\nChcete vytvořit další objednávku? (a/n): ")

    print("\nSimulace skladu byla ukončena.")