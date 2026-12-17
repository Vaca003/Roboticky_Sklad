## Simulace skladového robota

Tento repozitář obsahuje simulaci automatizovaného skladu, ve které robotická jednotka sbírá požadované komponenty ze skladových regálů a následně je doručuje na výdejní pult.

## Aktuální funkce

* Jednorozměrné uspořádání skladu s regály a výdejním pultem
* Více skladových regálů (`Regal`) s definovanými pozicemi, typy dílů a omezeným množstvím zásob
* Interaktivní vytváření vlastních objednávek s kontrolou platnosti zadaných hodnot
* Položky objednávky (`PolozkaObjednavky`) sledující požadované a sesbírané množství dílů a stav (splnění) celé objednávky
* Automatizovaný skladový robot (`Robot`) měřící vzdálenosti přesunů mezi regály a výdejním pultem
* Částečné plnění objednávek z více regálů v případě, že jeden regál nemá dostatek zásob
* Podrobné popisování všech procesů (pohybů robota, odebírání dílů a ukládání do krabice)
* Závěrečný souhrnný report zobrazující stav dokončení objednávky a zbývající zásoby ve všech regálech
* Kontinuální simulace umožňující uživateli zadávat více po sobě jdoucích objednávek při zachování aktuálního stavu skladu
* Možnost testování pomocí `assert` pro ověření klíčových operací skladu

## Schéma prostředí simulace

![Schéma prostředí simulace](images/Schema_Skladu.jpg)

## Struktura projektu

* `Roboticky_Sklad.py` – Hlavní program obsahující všechny třídy (`Regal`, `PolozkaObjednavky`, `Robot`), logiku interaktivního zadávání objednávek a simulační smyčku
* `Nastaveni_Simulace.py` – Konfigurace skladových regálů a komponent v nich uložených (umožňuje snadnou úpravu rozložení skladu)
* `Test.py` – Základní testování důležitých metod (`odeber_komponentu`, `pridej_kusy`, `zpracuj_objednavku`) pomocí `assert`

## Technologie

* Python 3.x

## Instalace

Ujistěte se, že máte nainstalovaný Python 3.x. Ke spuštění tohoto projektu nejsou potřeba žádné externí knihovny.

## Spuštění simulace

V terminálu přejděte do složky s projektem a spusťte simulaci pomocí následujícího příkazu:

```bash
python Roboticky_Sklad.py
```

Postupujte podle pokynů na obrazovce. Zadejte požadované počty kusů pro jednotlivé díly. Po dokončení zvolte, zda chcete vytvořit další objednávku.

Pro spuštění základních testů přejděte v terminálu do složky s projektem a použijte následující příkaz:

```bash
python Test.py
```