# Palette Studio

Projekt edukacyjny – ćwiczenie 4, opcja B  
**Identyfikator studenta (GitHub):** BolDevStudio  
**Wersja:** 1.1

![CI](https://github.com/BolDevStudio/palette-studio/actions/workflows/ci.yml/badge.svg)

## Cel i funkcje

Palette Studio to demonstracyjne narzędzie webowe do pracy z kolorami. Z przesłanego obrazu JPG, PNG lub WebP wyznacza do czterech dominujących kolorów HEX, oblicza współczynnik kontrastu dwóch kolorów zgodnie z WCAG oraz umożliwia eksport palety do pliku CSS. Odrzuca nieprawidłowe obrazy i kody HEX. Obrazy nie są zapisywane na stałe. Projekt ma charakter edukacyjny, nie produkcyjny.

![Zrzut ekranu aplikacji](docs/screenshot.png)

## Technologie i wymagania

- Python 3.14, Flask 3.1.3, Pillow 13.0.0
- HTML, CSS, JavaScript, Git, Docker, GitHub Actions
- Python 3.14 z modułem venv do uruchomienia lokalnego, Docker do uruchomienia kontenerowego oraz przeglądarka internetowa.

## Struktura projektu

```text
palette-studio/
├── .github/workflows/ci.yml
├── docs/screenshot.png
├── static/demo.png
├── templates/index.html
├── .dockerignore
├── .gitignore
├── app.py
├── Dockerfile
├── make_demo.py
├── requirements.txt
├── test_app.py
└── README.md
```

## Uruchomienie lokalne (Linux)

```bash
git clone https://github.com/BolDevStudio/palette-studio.git
cd palette-studio
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Otwórz http://127.0.0.1:5000. Zatrzymaj serwer przez Ctrl+C.

## Docker

```bash
docker build -t palette-studio:1.1 .
docker run -d --name palette-studio -p 127.0.0.1:8080:5000 palette-studio:1.1
curl -fsS http://127.0.0.1:8080/health
docker logs palette-studio
```

Aplikacja jest dostępna pod http://127.0.0.1:8080. Proces w kontenerze działa z ograniczonymi uprawnieniami. Na Kali polecenia Docker mogą wymagać sudo.

Zatrzymanie i usunięcie kontenera:

```bash
docker stop palette-studio
docker rm palette-studio
```

## Testy automatyczne

```bash
python -m unittest -v
```

Sześć testów weryfikuje endpoint /health, kontrast czerni i bieli, próg AA, generowanie palety oraz obsługę niepoprawnego obrazu i kodu HEX.

## GitHub Actions

Workflow Palette Studio CI automatycznie pobiera kod, przygotowuje Pythona, instaluje zależności, uruchamia testy, buduje obraz Docker, uruchamia kontener i sprawdza dostępność aplikacji przez curl.

- Run #1: błąd curl podczas rozruchu kontenera. Rozwiązaniem było ponawianie żądań.
- Run #2: wszystkie etapy zaliczone.
- Run #3: kontrolowany błąd testu – zmieniono oczekiwaną wartość kontrastu czerni i bieli z 21.0 na 20.0. CI wykryło AssertionError: 21.0 != 20.0.
- Run #4: przywrócono prawidłowe oczekiwanie 21.0, wszystkie etapy zakończyły się sukcesem.

## Wykorzystanie AI

ChatGPT pomógł w wyborze koncepcji, wygenerowaniu kodu i testów, przygotowaniu Dockerfile i workflow oraz analizie błędu CI. Student wybrał projekt i rozszerzenie eksportu CSS, uruchomił aplikację w Kali, wykonał testy, zweryfikował wyniki, przygotował repozytorium i wykonał zrzuty ekranu. Kod i wyniki zostały sprawdzone w rzeczywistym środowisku.

Repozytorium: https://github.com/BolDevStudio/palette-studio
