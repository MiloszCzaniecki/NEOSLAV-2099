# Dokończenie importu oryginalnej paczki

Oryginalny NEOSLAV-2099-alpha.zip z rozmowy zawiera 120 plików. Repozytorium na tym etapie jest częściowym importem. Nie używaj GitHubowego Download ZIP jako zamiennika oryginału.

1. Otwórz repozytorium w Codespaces lub sklonuj lokalnie. Po zmergowaniu PR #1 przejdź na aktualny main i utwórz osobny branch:

```bash
git switch main
git pull --ff-only
git switch -c feature/complete-alpha-import
```

2. Umieść oryginalny NEOSLAV-2099-alpha.zip w głównym katalogu repozytorium. Nie commituj samego archiwum. Importer wymaga Pythona 3.9 lub nowszego.
3. Wykonaj:

```bash
python3 tools/import_alpha.py NEOSLAV-2099-alpha.zip
git restore -- README.md
python3 tools/validate.py
git add -A
git status --short
```

Na Windowsie w razie potrzeby zastąp python3 przez py -3.

Importer sprawdza SHA-256, liczbę 120 plików oraz bezpieczne ścieżki. Rozpakowuje oryginalne wersje plików i nadpisuje częściowy import, w tym README. Polecenie git restore zachowuje rozszerzoną instrukcję uruchamiania z main. Oryginalny README można przejrzeć w ZIP-ie. Zanim zatwierdzisz zmiany, sprawdź różnice (również kod RPG i konfigurację), wynik walidacji oraz brak danych prywatnych.

4. Jeśli walidacja przejdzie i zawartość jest prawidłowa, wykonaj:

```bash
git commit -m "Import complete NEOSLAV alpha archive"
git push -u origin HEAD
```

Utwórz Pull Request do main. W nim zaktualizuj status kompletności w README i ROADMAP. Walidacja statyczna nie zastępuje testu na Paper. Nie otwieraj serwera publicznie, dopóki testy z TESTY.md nie zostaną wykonane.
