# Simple Flask App

## 1. Opis projektu

Aplikacja dydaktyczna napisana w Pythonie z wykorzystaniem frameworka Flask. Jej zadaniem jest wyświetlanie wiadomości tekstowej w przeglądarce internetowej.

Projekt realizowany w ramach zajęć dotyczących:

- Python i Flask
- Git i GitHub
- Docker i Docker Hub
- Continuous Integration (CI)
- Continuous Delivery / Deployment (CD)

## 2. Wymagania

- Python 3.11+
- pip
- Git
- Docker Desktop

## 3. Uruchomienie lokalne

Sklonuj repozytorium:

```bash
git clone <REPOSITORY_URL>
cd 2026_I_N_INFIh_LA-master
```

Utwórz środowisko wirtualne:

```bash
python3 -m venv .venv
```

Aktywuj środowisko:

```bash
source .venv/bin/activate
```

Zainstaluj zależności:

```bash
pip install -r requirements.txt
pip install -r test_requirements.txt
```

Uruchom aplikację:

```bash
python main.py
```

Aplikacja będzie dostępna pod adresem:

`http://localhost:5000`

## 4. Testowanie aplikacji

Uruchom testy oraz analizę kodu:

```bash
make lint && make test
```

Testy wykorzystują pytest, natomiast analiza kodu wykonywana jest za pomocą flake8.

## 5. Docker

### Budowanie obrazu

```bash
docker build -t dorian64852/hello-world-app:latest .
```

### Uruchomienie kontenera

```bash
docker run -d --name hello-world-test -p 5001:5000 dorian64852/hello-world-app:latest
```

Aplikacja będzie dostępna pod adresem:

`http://localhost:5001`

### Pobieranie obrazu z Docker Hub

```bash
docker pull dorian64852/hello-world-app:latest
```

### Docker Hub

Obraz aplikacji:

https://hub.docker.com/r/dorian64852/hello-world-app

## 6. Continuous Integration – CircleCI

Konfiguracja CircleCI będzie odpowiedzialna za automatyczne wykonywanie:

- instalacji zależności,
- analizy kodu (flake8),
- testów jednostkowych (pytest),
- budowania obrazu Docker,
- publikowania obrazu w Docker Hub.

## 7. Deployment – Microsoft Azure

Docelowym środowiskiem wdrożeniowym jest Azure Container Apps.

Aplikacja będzie uruchamiana jako kontener Docker, a wdrożenie zostanie zintegrowane z procesem CI/CD.

## 8. Autor

Projekt dydaktyczny – Simple Flask App.
