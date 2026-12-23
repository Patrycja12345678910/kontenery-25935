# Laboratorium 9 - Własny projekt Docker Compose

**Przedmiot:** Aplikacje w środowisku kontenerowym  
**Temat:** Własny projekt Docker Compose  
**Data wykonania:** 23.12.2026  
**Autor:** Patrycja Teska  
**Numer indeksu:** 25935  
**Grupa:** 235IC, A2

## 1. Cel laboratorium

Celem laboratorium było przygotowanie i uruchomienie aplikacji wielokontenerowej przy użyciu Docker Compose. W ramach zadania wykorzystano poznane wcześniej elementy Dockera, takie jak Dockerfile, sieci, wolumeny, healthcheck oraz komunikację pomiędzy kontenerami.

Do realizacji wybrano wariant A - Blog / CMS.

## 2. Opis projektu

W ramach laboratorium przygotowano prostą aplikację internetową do dodawania i przeglądania wpisów na blogu.

Aplikacja składa się z kilku usług:

- **Nginx** - wyświetla stronę internetową i przekazuje zapytania API do backendu.
- **Flask** - odpowiada za obsługę API, pobieranie i dodawanie wpisów.
- **PostgreSQL** - przechowuje wpisy dodane do bloga.
- **Redis** - zapisuje pobrane wpisy w pamięci podręcznej na 60 sekund.
- **Adminer** - pozwala przeglądać zawartość bazy danych przez przeglądarkę.
- **Prometheus** - służy do zbierania metryk.
- **Grafana** - umożliwia przedstawianie metryk na wykresach.

Wszystkie usługi zostały skonfigurowane w pliku `docker-compose.yaml`.

## 3. Diagram architektury

Poniżej znajduje się diagram architektury aplikacji.

Przepływ działania wygląda następująco:
- użytkownik wchodzi przez przeglądarkę na aplikację,
- żądanie trafia do **Nginx**,
- **Nginx** przekazuje je do **Flask API**,
- backend korzysta z **PostgreSQL** oraz **Redis**,
- **Adminer** umożliwia podgląd bazy danych,
- **Prometheus** zbiera metryki,
- **Grafana** prezentuje je na dashboardzie.

### Diagram architektury

![Diagram architektury](Screenshots/1.1.png)

## 4. Wymagania

Do uruchomienia projektu potrzebne są:

- Docker Desktop,
- Docker Compose,
- terminal, np. PowerShell lub Git Bash,
- przeglądarka internetowa.

Nie trzeba osobno instalować Pythona, PostgreSQL ani Redis, ponieważ działają one wewnątrz kontenerów.

## 5. Uruchomienie projektu

Najpierw należy przejść do folderu aplikacji:

```bash
cd lab09/blog-app
```

Następnie przygotować plik `.env` z danymi do połączenia z bazą PostgreSQL.

Przykładowa zawartość:

```dotenv
DB_PASSWORD=haslo_do_bazy
DB_NAME=blog
DB_USER=postgres
```

Po przygotowaniu konfiguracji można uruchomić aplikację:

```bash
docker compose up -d --build
```

Sprawdzenie uruchomionych kontenerów:

```bash
docker compose ps
```

Aplikacja jest dostępna pod adresem:

http://localhost

W celu zatrzymania i usunięcia kontenerów można użyć:

```bash
docker compose down
```

Polecenie nie usuwa wolumenów, dlatego dane PostgreSQL pozostają zapisane.

### Dodatkowe usługi

Panel Adminer można uruchomić poleceniem:

```bash
docker compose --profile debug up -d
```

Panel jest dostępny pod adresem:

http://localhost:8081

Monitoring można uruchomić poleceniem:

```bash
docker compose --profile monitoring up -d
```

Adresy usług monitoringu:

- Prometheus: http://localhost:9090
- Grafana: http://localhost:3000

### Porty aplikacji

| Usługa | Port | Opis |
|---|---|---|
| Nginx | 80 | Strona internetowa |
| Flask | 5000 (wewnętrzny) | Backend API |
| PostgreSQL | 5432 (wewnętrzny) | Baza danych |
| Redis | 6379 (wewnętrzny) | Pamięć podręczna |
| Adminer | 8081 | Panel bazy danych |
| Prometheus | 9090 | Zbieranie metryk |
| Grafana | 3000 | Dashboard monitoringu |

## 6. Dostępne endpointy API

Backend został przygotowany przy użyciu frameworka Flask.

| Metoda | Endpoint | Opis |
|---|---|---|
| GET | `/api/posts` | Pobranie wszystkich wpisów |
| POST | `/api/posts` | Dodanie nowego wpisu |
| GET | `/api/posts/search?q=Docker` | Wyszukiwanie wpisów po tytule |
| GET | `/health` | Sprawdzenie działania backendu |

Przykład pobrania wpisów:

```bash
curl http://localhost/api/posts
```

Przykład dodania nowego wpisu:

```bash
curl -X POST http://localhost/api/posts \
  -H "Content-Type: application/json" \
  -d '{"title":"Nowy post","content":"Treść nowego posta"}'
```

Przykład wyszukiwania wpisów:

```bash
curl "http://localhost/api/posts/search?q=Docker"
```

## 7. Zmienne środowiskowe

W projekcie wykorzystano zmienne środowiskowe, które umożliwiają konfigurację połączeń pomiędzy usługami.

| Zmienna | Znaczenie |
|---|---|
| `DB_HOST` | Adres kontenera bazy danych |
| `DB_NAME` | Nazwa bazy danych |
| `DB_USER` | Użytkownik PostgreSQL |
| `DB_PASSWORD` | Hasło użytkownika PostgreSQL |
| `REDIS_HOST` | Adres kontenera Redis |

Dane dostępowe do PostgreSQL są przechowywane lokalnie w pliku `.env`, który nie jest dodawany do repozytorium.

## 8. Testowanie aplikacji

### 8.1. Uruchomienie kontenerów

Po wykonaniu polecenia `docker compose up -d --build` wszystkie podstawowe usługi zostały poprawnie uruchomione.

Backend, PostgreSQL i Redis uzyskały status `healthy`.

![Uruchomione kontenery](Screenshots/2.8.2.png)

### 8.2. Działanie strony internetowej

Po otwarciu strony `http://localhost` wyświetlony został blog z formularzem dodawania postów oraz wpisami pobranymi z bazy PostgreSQL.

![Aplikacja w przeglądarce](Screenshots/2.8.1.png)

### 8.3. Test pamięci podręcznej Redis

Sprawdzono pobieranie postów przez endpoint `/api/posts`.

Przy pierwszym zapytaniu dane były pobierane z PostgreSQL. Przy kolejnym zapytaniu API zwróciło `"source": "cache"`, co potwierdziło działanie Redis.

![Test Redis](Screenshots/2.8.3.png)

### 8.4. Test odporności i trwałości danych

W pierwszym teście zatrzymano backend poleceniem:

```bash
docker compose stop backend
```

Następnie sprawdzono działanie API. Po ponownym uruchomieniu backendu aplikacja znowu poprawnie zwracała wpisy.

W kolejnym teście dodano wpis „Test trwałości”, a następnie usunięto i ponownie utworzono kontenery.

Wykorzystano polecenia:

```bash
docker compose down
docker compose up -d --build
```

Po ponownym uruchomieniu wpis nadal znajdował się w bazie danych. Potwierdziło to, że wolumen PostgreSQL poprawnie zachowuje dane.

![Test trwałości danych](Screenshots/3.2.png)

### 8.5. Panel Adminer

Uruchomiono dodatkowy profil `debug` i zalogowano się do PostgreSQL przez Adminera.

W panelu możliwe było przeglądanie tabeli `posts` i zapisanych w niej wpisów.

![Adminer](Screenshots/3.3.png)

## 9. Zadania samodzielne

### Zadanie 1 - Rozbudowa aplikacji

W ramach pierwszego zadania dodano możliwość wyszukiwania postów po tytule.

Do backendu dodano endpoint:

`GET /api/posts/search?q=tekst`

Wyszukiwanie wykorzystuje zapytanie SQL z operatorem `ILIKE`, dzięki czemu nie rozróżnia wielkich i małych liter.

Na stronie internetowej dodano również pole wyszukiwania i przycisk „Szukaj”.

Po wpisaniu słowa „Docker” aplikacja wyświetliła tylko wpisy zawierające to słowo w tytule.

![Wyszukiwanie postów](Screenshots/zad1.1.png)

### Zadanie 2 - Monitoring Prometheus i Grafana

Do pliku Docker Compose dodano usługi Prometheus i Grafana, które można uruchomić za pomocą profilu `monitoring`.

Prometheus został skonfigurowany do zbierania własnych metryk co 15 sekund.

Wykonano zapytanie:

```promql
up
```

Otrzymana wartość `1` potwierdziła poprawne zbieranie metryk.

![Prometheus](Screenshots/zad2.1.png)

Następnie połączono Grafanę z Prometheusem jako źródłem danych i przygotowano dashboard „Docker Monitoring” z wykresem przedstawiającym wynik zapytania `up`.

![Grafana](Screenshots/zad2.2.png)


### Zadanie 3 - GitHub Actions (CI/CD)

W ostatnim zadaniu przygotowano plik:

`.github/workflows/lab09-ci.yml`

Workflow został skonfigurowany tak, aby po wysłaniu zmian związanych z laboratorium na GitHuba automatycznie:

1. Pobierał kod projektu.
2. Sprawdzał konfigurację Docker Compose.
3. Budował obraz backendu.
4. Uruchamiał kontenery.
5. Testował pobieranie wpisów przez API.
6. Testował dodawanie nowego wpisu.
7. Zatrzymywał kontenery po zakończeniu testów.

Po wykonaniu `git push` workflow uruchomił się automatycznie i zakończył sukcesem.

![GitHub Actions](Screenshots/zad3.png)

## 10. Podsumowanie

W ramach laboratorium udało się przygotować i uruchomić aplikację blogową wykorzystującą Docker Compose.

Sprawdzono komunikację pomiędzy kontenerami, działanie pamięci podręcznej Redis oraz zachowanie danych PostgreSQL po ponownym utworzeniu kontenerów.

Dodatkowo rozbudowano aplikację o wyszukiwanie postów, skonfigurowano podstawowy monitoring w Prometheus i Grafanie oraz przygotowano automatyczne budowanie i testowanie projektu za pomocą GitHub Actions.

Laboratorium pozwoliło mi lepiej zrozumieć, w jaki sposób można połączyć kilka usług w jedną działającą aplikację.
