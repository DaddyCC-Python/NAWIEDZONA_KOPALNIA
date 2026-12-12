# NAWIEDZONA KOPALNIA

**Przeglądarkowa gra przygodowa stworzona w Pythonie z wykorzystaniem frameworka Django.**

## Opis projektu

NAWIEDZONA KOPALNIA to jednoosobowa gra przeglądarkowa utrzymana w klimacie horroru. Gracz wciela się w wybraną postać i wyrusza na niebezpieczną wyprawę do opuszczonej kopalni, gdzie musi mierzyć się z przeciwnikami, pułapkami i kolejnymi wyzwaniami.

Projekt powstał w celu praktycznego rozwijania umiejętności programowania w Pythonie, tworzenia aplikacji internetowych oraz projektowania logiki i mechanizmów gry.

## Technologie

- **Python** – język programowania.
- **Django** – framework aplikacji internetowych.
- **SQLite** – relacyjna baza danych.
- **HTML** – struktura stron aplikacji.
- **CSS** – warstwa wizualna.

## Najważniejsze funkcjonalności

- Wybór postaci na podstawie przygotowanych wzorców.
- Tworzenie i zarządzanie postacią gracza.
- System wypraw i przebiegu rozgrywki.
- Eksploracja kolejnych lokacji kopalni.
- System przeciwników z indywidualnymi punktami zdrowia.
- Mechanika walki i zadawania obrażeń.
- Pułapki oraz możliwość uniknięcia ich skutków.
- Starcie z przeciwnikiem końcowym.
- Obsługa zakończenia i ponownego rozpoczęcia gry.

## Mechanika gry

Rozgrywka opiera się na przechodzeniu przez kolejne etapy wyprawy. Gracz podejmuje decyzje dotyczące dalszej eksploracji, walczy z przeciwnikami i musi reagować na pojawiające się zagrożenia.

Istotnym elementem projektu jest obsługa stanu gry i postaci, w tym punktów zdrowia, wyboru postaci oraz zakończenia lub rozpoczęcia nowej wyprawy.

## Struktura i rozwiązania techniczne

Projekt wykorzystuje architekturę Django, w tym modele danych, widoki, szablony HTML oraz mechanizmy obsługi żądań użytkownika.

Logika rozgrywki została zaimplementowana po stronie aplikacji, a dane związane z postacią i przebiegiem gry są obsługiwane z wykorzystaniem bazy SQLite.

Konfiguracja projektu uwzględnia zmienne środowiskowe, oddzielając ustawienia lokalne od konfiguracji przeznaczonej do uruchomienia na serwerze.

## Uruchomienie lokalne

Projekt wymaga zainstalowanego Pythona oraz środowiska wirtualnego.

1. Sklonuj repozytorium:

   `git clone https://github.com/DaddyCC-Python/NAWIEDZONA_KOPALNIA.git`

2. Przejdź do katalogu projektu:

   `cd NAWIEDZONA_KOPALNIA`

3. Utwórz i aktywuj środowisko wirtualne:

   `python3 -m venv venv`

   macOS / Linux:

   `source venv/bin/activate`

   Windows:

   `venv\Scripts\activate`

4. Zainstaluj wymagane zależności:

   `pip install -r requirements.txt`

5. Przygotuj lokalny plik `.env` na podstawie `.env.example` i uzupełnij wymagane zmienne środowiskowe.

6. Wykonaj migracje bazy danych:

   `python manage.py migrate`

7. Uruchom lokalny serwer:

   `python manage.py runserver`

Aplikacja będzie dostępna pod adresem `http://127.0.0.1:8000/`.

## Status projektu

Projekt demonstracyjny rozwijany jako element portfolio programistycznego. Stanowi praktyczne zastosowanie Pythona i Django do tworzenia aplikacji internetowej zawierającej własną logikę biznesową i mechanikę gry.