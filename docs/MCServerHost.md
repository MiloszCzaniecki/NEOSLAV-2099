# Hotfix: MCServerHost / Paper 26.4 (13.12.2026)

Log z hostingu: `paper-26.4.jar`, `Starting minecraft server version 26.4`, `Failed to load function neoslav:build/start`, błąd parsowania linii 2 po gamerule. Nie jest to awaria całego Paper (w logu jest Done).

Przyczyna: od 1.21.11 Mojang zmienił nazwy gamerule na namespaced snake_case, usuwając m.in. doFireTick. ViaVersion/ViaBackwards tłumaczą protokół klienta, a nie komendy datapacka. W logu widać oba te pluginy, ale nie Skript. Oficjalne Skript 2.17.0 deklaruje obsługę do 26.3, a 2.16.0 do 26.2. Nie potwierdzono obsługi Paper 26.4.

## Zalecane: uruchomienie pełnej alphy na Paper 1.21.4

1. Stop; wykonaj backup plików i świata. W panelu MCServerHost wybierz zmianę oprogramowania serwera na Paper **1.21.4**, nie latest. Użyj Java 21.
2. Użyj nowego, pustego świata. Nie otwieraj świata zapisanego przez 26.4 na 1.21.4 (downgrade jest ryzykowny). Zachowaj jego kopię oddzielnie.
3. Przywróć zawartość server z pełnego oryginalnego ZIP-a, zachowując adres/port przydzielony przez hosting. Pozostaw whitelistę i online-mode. Wgraj Skript 2.16.0 JAR do plugins/ (sam neoslav.sk nie wystarcza). Nie stosuj poniższej poprawki 26.4 na 1.21.4.
4. Start. W konsoli: version, plugins, datapack list enabled, sk reload neoslav. Oczekuj Paper 1.21.4 oraz Skript i braku błędów.
5. Na świeżym płaskim świecie o powierzchni Y=63 wykonaj execute in minecraft:overworld run function neoslav:build/start. Po zakończeniu save-all. Szczegóły w README.

## Alternatywa: eksperymentalna poprawka generatora na Paper 26.4

To poprawka konkretnego błędu parsowania gamerule, **nie port całego MMORPG**. Nie uruchomiono Paper 26.4 w środowisku testowym. Pozostałe polecenia, formaty danych, resource pack i NBT mobów mogą wymagać migracji.

1. Stop i backup. Użyj pełnej paczki, nie niekompletnego drzewa repozytorium.
2. W panelu zastąp zawartość pliku world/datapacks/neoslav/data/neoslav/function/build/start.mcfunction zawartością [wersji 26.4](../compat/paper-26.4/start.mcfunction). Pozostałe funkcje zostaw na miejscu.
3. Start i sprawdź log pod kątem Failed to load function oraz datapack list enabled. Nie generuj miasta, jeśli występują błędy lub świat nie jest świeży i płaski.
4. Jeśli nie ma błędów, w konsoli uruchom execute in minecraft:overworld run function neoslav:build/start. Sprawdź, czy wszystkie dzielnice zostały wygenerowane. Bez kompatybilnego Skript nie zadziałają /neo, misje, klasy i ekonomia. Nie otwieraj publicznie.

Zmieniono 12 reguł, w tym doFireTick -> fire_spread_radius_around_player 0; dodano pvp=false jako gamerule, bo w nowszych wersjach nie wystarcza ustawienie z server.properties. Nie zmieniono metadanych datapacka: log potwierdza próbę parsowania jego funkcji, ale pełna migracja do formatu 129.0 wymaga odrębnych testów.

Źródła:
- https://www.minecraft.net/en-us/article/minecraft-java-edition-1-21-11
- https://www.minecraft.net/en-us/article/minecraft-java-edition-26-4
- https://github.com/SkriptLang/Skript/releases
- https://www.mcserverhost.com/community/guides/how-to-change-your-server-software
