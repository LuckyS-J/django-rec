Repozytorium zawiera dwa niezależne projekty Django:

1. **Walidator PESEL** (`pesel_task`)
2. **Przetwarzanie tekstu** (`text_task`)

Każdy projekt posiada własny plik `manage.py`, więc należy je uruchamiać osobno.

---

### Uruchomienie zadania z PESEL-em

1. Przejdź do katalogu projektu:
   ```
   cd pesel_task

2. Uruchom serwer deweloperski:
   ```
   python manage.py runserver

3. Otwórz w przeglądarce:
   ```
   http://127.0.0.1:8000/

### Uruchomienie zadania z tekstem

1. Przejdź do katalogu projektu:
   ```
   cd text_task

2. Uruchom serwer deweloperski:
   ```
   python manage.py runserver

3. Otwórz w przeglądarce:
   ```
   http://127.0.0.1:8000/