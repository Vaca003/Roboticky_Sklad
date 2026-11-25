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