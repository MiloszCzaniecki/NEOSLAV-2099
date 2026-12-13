# Import oryginalnej paczki

Repozytorium nie jest jeszcze pełną paczką serwerową. Oryginalny ZIP ma 120 plików. Pobierz NEOSLAV-2099-alpha.zip z rozmowy, a następnie w GitHub Codespaces otwartym na gałęzi feature/alpha-import prześlij ZIP do głównego katalogu repozytorium.

Uruchom:
```bash
python3 tools/import_alpha.py NEOSLAV-2099-alpha.zip
python3 tools/validate.py
git add .
git status --short
git commit -m "Import complete NEOSLAV 0.1.0-alpha archive"
git push origin HEAD
```

Importer sprawdza sumę SHA-256 oryginału, liczbę plików i ścieżki. Nadpisuje celowo pliki zaimportowane częściowo, w tym README. Zachowuje nowe narzędzia, roadmapę i .gitignore. Nie wypakowuje niezweryfikowanego archiwum. Git add nie powinno dodawać oryginalnego ZIP-a, ponieważ jest ignorowany.

Przed uruchomieniem serwera przejdź wszystkie testy z TESTY.md. Nie kopiuj ustawień sieci hostingu w ciemno; zachowaj port przypisany przez Craftlands. Na razie brak automatycznego wdrożenia i dostępu do hostingu.
