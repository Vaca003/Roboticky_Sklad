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
                f"[{self.jmeno}] Přesouvám se k: {nazev_cile} "
                f"(pozice {self.aktualni_pozice} -> {cilova_pozice}, vzdálenost: {vzdalenost} m)..."
            )
            self.aktualni_pozice = cilova_pozice
    
    def zpracuj_objednavku(self, objednavka, regaly):
        # Projde všechny položky objednávky, pokusí se je sesbírat a uložit do krabice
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

                    # 3. krok: Robot odveze díly zpět do krabice na balicí stanici (pozice 0)
                    self.presun_se(0, "Balicí stanice (krabice)")
                    print(
                        f"   [LOG] Vloženo do krabice. Stav položky '{polozka.dil}': "
                        f"{polozka.ziskany_pocet}/{polozka.pozadovany_pocet} ks ({polozka.stav})."
                    )

    def _vypis_zaverecny_report(self, objednavka, regaly):
        # Vypíše souhrnný výsledek celé objednávky a konečný stav skladu
        print("\n=== ZÁVĚREČNÝ REPORT OBJEDNÁVKY ===")
        vse_splneno = True

        for p in objednavka:
            print(f"- {p.dil}: {p.ziskany_pocet}/{p.pozadovany_pocet} ks -> Stav: {p.stav}")
            if p.stav != "splněno":
                vse_splneno = False

        print("\nVÝSLEDEK DODÁNÍ:")
        if vse_splneno:
            print("ÚSPĚCH: Celou objednávku se podařilo kompletně sestavit do krabice.")
        else:
            print("NEÚSPĚCH: Objednávka je nekompletní z důvodu nedostatku dílů ve skladu.")

        print("\nKONEČNÝ STAV REGÁLŮ VE SKLADU:")
        for r in regaly:
            print(f"- {r.nazev} ({r.dil}): zbývá {r.pocet} ks")