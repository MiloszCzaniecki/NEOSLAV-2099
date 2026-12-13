# NEOSLAV 2099

> Bogowie nie umarli. Zostali skompilowani.

Słowiański cyberpunk MMORPG dla Minecraft Java Edition, z 13 dzielnicami, czterema klasami, kampanią PvE, bossami, kredytami i gildiami.

**Status: 0.1.0-alpha — częściowy import na GitHub.** Oryginalna paczka NEOSLAV-2099-alpha.zip (120 plików) zawiera też generator miasta i resource pack. Samo pobranie bieżącego repozytorium nie wystarczy do uruchomienia pełnej gry. Poniżej opisano uruchomienie z pełnego ZIP-a oraz uzupełnienie repozytorium. Silnik gry i pluginy pobiera się oddzielnie. Nie przeprowadzono jeszcze testów w działającym Minecraft.

> **MCServerHost / błąd gamerule:** Jeśli konsola pokazuje Paper 26.4, hosting wybrał inną wersję niż wymagana. Ustaw Paper 1.21.4 i Java 21 na świeżym świecie. Jest też eksperymentalny hotfix generatora 26.4, ale nie pełnego RPG. [Instrukcja naprawy](docs/MCServerHost.md).

## 1. Wymagania

| Element | Wersja / ustawienie |
| --- | --- |
| Minecraft Java Edition (klient) | 1.21.4 |
| Silnik serwera | Paper 1.21.4 |
| Java | 21 |
| Skript | 2.16.0 (obsługuje Paper 1.21.4) |
| Hosting docelowy | Craftlands, 8 GB RAM, do 50 graczy |
| Pluginy | darmowe, bez modów po stronie klienta |

Pobierz:
- [Java 21 (Eclipse Temurin)](https://adoptium.net/temurin/releases/?version=21)
- [Paper 1.21.4](https://papermc.io/downloads/paper) — wybierz dokładnie wersję 1.21.4, nie najnowszą wersję Minecrafta.
- [Skript 2.16.0](https://hangar.papermc.io/SkriptLang/Skript/versions/2.16.0) — pobierz plik JAR.
- Oryginalny NEOSLAV-2099-alpha.zip z rozmowy projektowej w ChatGPT. Alternatywnie po pełnym imporcie użyj katalogu server z GitHuba.

Wersja 1.21.4 jest przypięta dla prototypu. Przed publicznym otwarciem sprawdź wsparcie i poprawki bezpieczeństwa oraz ewentualnie zaplanuj aktualizację.

## 2. Pierwsze uruchomienie lokalnie (Windows)

Nie musisz kupować hostingu, żeby przetestować grę.

1. Zainstaluj Java 21. W PowerShell sprawdź poleceniem `java -version`, czy aktywna wersja to 21.
2. Rozpakuj oryginalny ZIP, np. do `C:\Games\NEOSLAV-2099`. Wejdź do katalogu `server` w rozpakowanej paczce. Użyj nowego katalogu, nie istniejącego świata.
3. Umieść pobrany Paper JAR w katalogu `server` i zmień jego nazwę na `paper.jar`. Umieść Skript JAR w `server/plugins/`. Nie usuwaj istniejących folderów ze skryptem i datapackiem.
4. Sprawdź układ plików:

```text
server/
  paper.jar
  server.properties
  server-icon.png
  plugins/
    Skript.jar
    Skript/
      scripts/
        neoslav.sk
  world/
    datapacks/
      neoslav/
        pack.mcmeta
        data/
```

5. W Eksploratorze plików otwórz katalog `server`, wpisz `powershell` w pasku adresu i naciśnij Enter. Uruchom serwer:

```powershell
java -Xms1G -Xmx4G -jar paper.jar --nogui
```

4 GB to propozycja do testów na jednym komputerze; dostosuj heap do dostępnego RAM, pozostawiając pamięć systemowi i klientowi Minecraft.

6. Pierwszy start powinien utworzyć `eula.txt` i zakończyć się. Przeczytaj [Minecraft EULA](https://www.minecraft.net/en-us/eula). Jeśli akceptujesz warunki, zmień w pliku `eula=false` na `eula=true`, zapisz i ponownie uruchom polecenie z punktu 5.
7. Poczekaj na komunikat `Done` w konsoli. Przejdź do sekcji 3, aby załadować RPG i zbudować miasto.

**Opcjonalny start.bat:** utwórz plik w katalogu server (rozszerzenie .bat, nie .bat.txt):

```bat
@echo off
cd /d "%~dp0"
java -Xms1G -Xmx4G -jar paper.jar --nogui
pause
```

Później uruchamiaj go dwuklikiem. Nie uruchamiaj dwóch instancji na tym samym świecie.

## 3. Inicjalizacja świata i pierwsza gra

Polecenia poniżej wpisuj w konsoli serwera, bez początkowego ukośnika. Zastąp TWOJ_NICK rzeczywistym nickiem konta Minecraft.

```text
whitelist on
whitelist add TWOJ_NICK
plugins
datapack list enabled
sk reload neoslav
```

Skript powinien być aktywny; datapack file/neoslav powinien być włączony; przeładowanie skryptu musi zakończyć się bez błędów. Jeżeli datapack jest dostępny, ale wyłączony, użyj `datapack enable "file/neoslav"` i sprawdź ponownie. Nie kontynuuj w razie błędów.

Konfiguracja tworzy płaski świat z powierzchnią na Y=63. Zanim zbudujesz miasto, zweryfikuj, że używasz świeżego płaskiego świata z paczki. Możesz sprawdzić wysokość w grze (F3 — pozycja gracza stojącego na powierzchni Y=64); nie buduj na istniejącej mapie.

W konsoli wykonaj **tylko raz**:

```mcfunction
execute in minecraft:overworld run function neoslav:build/start
```

Generator buduje hub i 13 dzielnic etapami. Obserwuj konsolę do komunikatu `City generation complete`, następnie wpisz `save-all`. Nie restartuj serwera podczas generowania. Funkcja zmienia reguły gry i bloki; nie powtarzaj jej na świecie z postępem graczy. Po przerwaniu budowania odtwórz świeży świat z backupu.

### Jak wejść do gry

1. Otwórz oficjalny Minecraft Launcher i wybierz Java Edition 1.21.4.
2. Multiplayer → Direct Connection → `localhost:25565` (jeżeli nie zmieniono domyślnego portu).
3. Połącz się jako gracz z whitelisty. Nie potrzebujesz OP.

| Komenda w grze | Zastosowanie |
| --- | --- |
| /neo | Menu tekstowe |
| /klasa grom | Przykładowy wybór klasy |
| /profil | Poziom, XP, kredyty |
| /misja | Aktualna misja |
| /polowanie | Walka z przeciwnikami |
| /implant | Umiejętność klasy |
| /boss | Boss po wykonaniu polowania |
| /mapa | Lista 13 dzielnic |
| /hub | Powrót do centrum |
| /sklep | Zakupy |
| /rdzenie | Kolekcja reliktów |

Aby bezpiecznie wyłączyć serwer, wpisz `stop` w jego konsoli.

## 4. Instalacja na Craftlands (8 GB RAM)

1. W [Craftlands](https://craftlands.host/minecraft/minecraft) zamów nowy plan 8 GB, wybierz Paper 1.21.4 i Javę 21. Nie kupuj hostingu tylko do pierwszych testów lokalnych.
2. Zatrzymaj serwer. Przez SFTP (np. FileZilla) prześlij **zawartość** katalogu server z pełnej paczki do głównego katalogu hostingu, a nie sam folder server. JAR Paper zapewnia panel; wgraj Skript JAR do plugins/.
3. Jeżeli panel wcześniej wygenerował świat, wykonaj backup. Na nowym, pustym serwerze odłóż stary świat jako world_old, aby generator flat zadziałał od pierwszego startu. Skopiuj world/datapacks/neoslav z pełnej paczki. Nigdy nie usuwaj istniejących danych graczy bez backupu.
4. Przenieś ustawienia server.properties z paczki, ale zachowaj port, adres i ustawienia sieciowe przydzielone przez hosting. Pozostaw online-mode=true, white-list=true, enforce-whitelist=true. Zaakceptuj EULA samodzielnie.
5. Uruchom serwer w panelu i wykonaj wszystkie komendy z sekcji 3 w konsoli panelu. Łącz się przez adres:port podany przez Craftlands zamiast localhost.
6. Jeśli panel pozwala na ręczne ustawienie JVM, proponowane flagi to `-Xms2G -Xmx6G`. Nie duplikuj flag panelu ani nie przydzielaj JVM całych 8 GB. Ustawienia paczki: max-players=50, view-distance=6, simulation-distance=4.
7. Przed publicznym otwarciem zainstaluj i przetestuj LuckPerms, GrimAC, wykonaj backup oraz testy z TESTY.md. Dopiero po pozytywnych testach wyłącz whitelistę. 50 to limit wejść, nie gwarancja wydajności.

### Darmowe pluginy

| Plugin | Rola |
| --- | --- |
| [Skript](https://hangar.papermc.io/SkriptLang/Skript/versions/2.16.0) | Wymagany silnik autorskich mechanik |
| [LuckPerms](https://luckperms.net/download) | Uprawnienia i rangi |
| [GrimAC](https://modrinth.com/plugin/grimac) | Antycheat — sprawdzić zgodność z implantami |
| [Chunky](https://modrinth.com/plugin/chunky) | Opcjonalne pregenerowanie mapy |
| [CoreProtect](https://github.com/PlayPro/CoreProtect/releases) | Opcjonalny audyt zmian |
| [spark](https://docs.papermc.io/paper/profiling/) | Monitoring wydajności, wbudowany w Paper |

Dobierz wydania pluginów zgodne z 1.21.4. Nie instaluj dodatkowego silnika ekonomii lub questów bez potrzeby.

## 5. Resource pack

Opcjonalnie udostępnij oryginalny NEOSLAV-resourcepack.zip pod publicznym, bezpośrednim adresem HTTPS. W server.properties ustaw:

```properties
resource-pack=https://TWOJ-HOST/NEOSLAV-resourcepack.zip
resource-pack-sha1=621be7e37e472c8b5702e943142022dff3ce2579
require-resource-pack=false
```

Podany SHA-1 dotyczy oryginalnego ZIP-a. Po każdej zmianie paczki oblicz go ponownie. Na Windowsie: `Get-FileHash NEOSLAV-resourcepack.zip -Algorithm SHA1`. Zrestartuj serwer. Własne ikony reliktów wymagają paczki, ale zapis ich zdobycia działa niezależnie.

## 6. Typowe problemy

| Problem | Rozwiązanie |
| --- | --- |
| java nie jest rozpoznawane | Zainstaluj Java 21 i sprawdź PATH, otwórz nowe okno PowerShell. |
| UnsupportedClassVersionError | Sprawdź aktywną wersję Java i zgodność JAR. |
| Unable to access jarfile paper.jar | Sprawdź nazwę JAR oraz aktualny katalog. |
| Failed to bind to port | Sprawdź czy inny serwer już używa portu; na hostingu użyj przydzielonego portu. |
| Unknown function neoslav:build/start | Sprawdź kompletność paczki, ścieżkę datapacka i datapack list enabled. |
| /neo nie działa | Sprawdź obecność Skript.jar, neoslav.sk i błędy z sk reload neoslav. |
| You are not whitelisted | Dodaj właściwy nick przez whitelist add w konsoli. |
| Świat nie jest płaski | Zatrzymaj serwer i przygotuj nowy pusty świat z prawidłowym server.properties. |
| Niskie TPS | Użyj spark tps i spark profiler start --timeout 120; sprawdź CPU, MSPT, liczbę mobów i RAM. |

W razie problemu zachowaj log z konsoli (bez sekretów). Nie wyłączaj online-mode ani whitelisty jako obejścia błędów.

## 7. Development

- [Jak dokończyć import oryginalnego ZIP-a](docs/IMPORT.md)
- [Roadmapa](ROADMAP.md)
- [Testy akceptacyjne](TESTY.md)
- [Manifest 13 dzielnic](design/districts.json)

`main` jest główną gałęzią projektu; zmiany przez branche i pull requesty. Nie przechowujemy kluczy SFTP, haseł, danych graczy, JAR-ów silnika ani wygenerowanych światów w repozytorium. Kopie świata, magazynu zmiennych Skript i konfiguracji przechowuj osobno. GitHub Actions i automatyczny deployment nie są jeszcze skonfigurowane.

**Alpha nie jest gotowa do publicznego wydania.** Trzeba dokończyć import, zweryfikować parser Skript, datapack i rozgrywkę, a następnie przetestować 10/25/50 graczy. Nie potwierdzono 20 TPS przy 50 graczach.
