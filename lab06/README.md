# Laboratorium 6 - Docker Compose: zaawansowane scenariusze

**Przedmiot:** Aplikacje w środowisku kontenerowym  
**Temat:** Docker Compose - zaawansowane scenariusze  
**Data wykonania:** 30.11.2026  
**Autor:** Patrycja Teska  
**Numer indeksu:** 25935  
**Grupa:** 235IC, A2

## 1. Cel laboratorium

Celem laboratorium było poznanie bardziej zaawansowanych możliwości Docker Compose. Podczas ćwiczeń przygotowano konfiguracje dla różnych środowisk, wykorzystano profile, skalowanie usług, reverse proxy, monitoring, sekrety i logowanie. Uruchomiono również przykładową aplikację. 

## 2. Wstęp teoretyczny

Docker Compose umożliwia uruchamianie i zarządzanie wieloma usługami na podstawie plików YAML. Za pomocą dodatkowych plików konfiguracyjnych można dostosować aplikację do środowiska developerskiego i produkcyjnego. Profile pozwalają wybierać uruchamiane usługi, a skalowanie umożliwia uruchomienie kilku instancji jednej aplikacji.

Do zarządzania ruchem między instancjami może służyć Nginx jako reverse proxy. Stan kontenerów można obserwować za pomocą Prometheusa i Grafany. Docker Compose obsługuje również mechanizmy przechowywania sekretów, konfigurację logowania oraz sieci i wolumeny.

## 3. Przebieg ćwiczeń

### Ćwiczenie 1.1 - Development vs Production

**Opis:**

Przygotowano konfigurację aplikacji Flask z osobnymi ustawieniami dla środowiska developerskiego i produkcyjnego. Wykorzystano dodatkowe pliki Compose do nadpisywania wybranych ustawień. Następnie uruchomiono oba warianty i sprawdzono ich działanie.

**Użyte polecenia:**

```bash
docker compose up -d --build
docker compose ps
docker compose down
docker compose -f docker-compose.yaml -f docker-compose.prod.yaml up -d --build
curl http://localhost:5000
docker compose -f docker-compose.yaml -f docker-compose.prod.yaml down
```

**Wynik działania:**

Udało się uruchomić aplikację w dwóch wariantach konfiguracji i sprawdzić różnice między środowiskami.

**Screenshoty:**

![Środowisko developerskie](screenshots/1.1.1.png)

*Rysunek 1. Uruchomienie aplikacji w środowisku developerskim.*

![Środowisko produkcyjne](screenshots/1.1.2.png)

*Rysunek 2. Uruchomienie aplikacji w środowisku produkcyjnym.*

### Ćwiczenie 2.1 - Profile Docker Compose

**Opis:**

Przygotowano konfigurację Docker Compose z profilami `debug` i `monitoring`. Najpierw uruchomiono podstawowe usługi `app` i `db`, a następnie sprawdzono działanie dodatkowych usług po włączeniu poszczególnych profili.

Przetestowano również jednoczesne uruchomienie obu profili.

**Użyte polecenia:**

```bash
# Bez profili — tylko app i db
docker compose up -d
docker compose ps

# Z profilem debug
docker compose --profile debug up -d
docker compose ps

# Z profilem monitoring
docker compose --profile monitoring up -d
docker compose ps

# Oba profile
docker compose --profile debug --profile monitoring up -d
docker compose ps

docker compose --profile debug --profile monitoring down
```

**Wynik działania:**

Bez profili uruchomiono tylko podstawowe usługi `app` i `db`. Po włączeniu profilu `debug` lub `monitoring` uruchamiane były dodatkowe usługi przypisane do danego profilu. Sprawdzono także działanie obu profili jednocześnie.

**Screenshot:**

![Profile Docker Compose](screenshots/2.1.png)

*Rysunek 3. Sprawdzenie działania profili debug i monitoring w Docker Compose.*

### Ćwiczenie 3.1 - Nginx jako reverse proxy 

**Opis:**

Przygotowano aplikację Flask oraz serwer Nginx działający jako reverse proxy. Następnie uruchomiono trzy instancje aplikacji i sprawdzono kierowanie zapytań do różnych kontenerów.

**Użyte polecenia:**

```bash
docker compose up -d --build --scale app=3
docker compose ps
curl http://localhost:8087
docker compose down
```

**Wynik działania:**

Nginx obsługiwał żądania kierowane do trzech instancji aplikacji. Kolejne zapytania zwracały różne identyfikatory kontenerów, co potwierdziło rozdzielanie ruchu.

**Screenshot:**

![Reverse proxy i skalowanie](screenshots/3.1.png)

*Rysunek 4. Skalowanie aplikacji Flask i rozdzielanie zapytań przez Nginx.*

### Ćwiczenie 4.1 - Monitoring za pomocą Prometheusa i Grafany

**Opis:**

Uruchomiono środowisko monitorujące z wykorzystaniem Prometheusa, Grafany i cAdvisora. Sprawdzono dostępność usług monitorowanych przez Prometheus, a następnie skonfigurowano panel w Grafanie do prezentacji danych o kontenerach.

**Użyte polecenia:**

```bash
docker compose up -d
# Prometheus: http://localhost:9090
# Grafana: http://localhost:3000 (admin/admin)
# cAdvisor: http://localhost:8088

# W Grafana dodaj data source:
# Prometheus, URL: http://prometheus:9090
docker compose down
```

**Wynik działania:**

Prometheus pokazywał działające cele monitorowania, a Grafana umożliwiła wyświetlenie danych na wykresie.

**Screenshoty:**

![Cele monitorowania Prometheus](screenshots/4.1.png)

*Rysunek 5. Sprawdzenie celów monitorowania w Prometheusie.*

![Panel Grafany](screenshots/4.2.png)

*Rysunek 6. Wizualizacja danych o kontenerach w Grafanie.*

### Ćwiczenie 5.1 - Sekrety Docker Compose

**Opis:**

Przygotowano pliki zawierające przykładowe sekrety i udostępniono je kontenerowi przez mechanizm `secrets` w Docker Compose. Następnie sprawdzono obecność plików wewnątrz kontenera, w katalogu `/run/secrets/`.

**Użyte polecenia:**

```bash
docker compose up -d
MSYS_NO_PATHCONV=1 docker compose exec app ls -la /run/secrets/
docker compose down -v
```

**Wynik działania:**

Pliki sekretów były dostępne wewnątrz kontenera we wskazanym katalogu. Zawartości sekretów nie umieszczono w sprawozdaniu.

**Screenshot:**

![Sekrety Docker Compose](screenshots/5.1.png)

*Rysunek 7. Sprawdzenie plików sekretów w kontenerze.*

### Ćwiczenie 6 - Logowanie kontenerów

**Opis:**

Skonfigurowano logowanie w Docker Compose. Wysłano serię zapytań HTTP do aplikacji przez Nginx, a następnie sprawdzono wpisy w logach kontenerów.

**Użyte polecenia:**

```bash
docker compose up -d
docker compose logs --tail 10 app
docker compose down
```

**Wynik działania:**

W logach pojawiły się wpisy dotyczące obsłużonych zapytań HTTP, w tym odpowiedzi o statusie 200.

### Ćwiczenie 7.1 - Aplikacja Django + React

**Opis:**

Uruchomiono przykładową aplikację składającą się z backendu Django i frontendu React. Sprawdzono działanie interfejsu w przeglądarce oraz możliwość dodania przykładowego zadania na liście TODO.

**Użyte polecenia:**

```bash
docker compose up -d --build
docker compose ps
docker compose down
```

**Wynik działania:**

Aplikacja została poprawnie uruchomiona. Frontend React wyświetlał listę zadań i umożliwiał dodanie nowej pozycji.

**Screenshot:**

![Aplikacja Django i React](screenshots/7.1.png)

*Rysunek 8. Działanie aplikacji Django i React w przeglądarce.*

## 4. Zadania samodzielne

### Zadanie 1 - ELK Stack

**Opis:**

Przygotowano konfigurację Docker Compose z trzema usługami: Elasticsearch, Logstash i Kibana. Logstash generował pięć przykładowych wiadomości i przesyłał je do indeksu `lab06-logs` w Elasticsearch. Następnie utworzono widok danych w Kibanie i wyświetlono zapisane logi.

**Użyte polecenia:**

```bash
docker compose config -q
docker compose up -d
docker compose ps
curl http://localhost:9201
curl "http://localhost:9201/_cat/indices?v"
docker compose down
```

**Wynik działania:**

Elasticsearch zapisał pięć dokumentów w indeksie `lab06-logs`. Kibana umożliwiła ich wyświetlenie w zakładce Discover.

**Screenshot:**

![Logi w Kibanie](screenshots/zad1.1.png)

*Rysunek 9. Wyświetlenie pięciu testowych logów w Kibanie.*

### Zadanie 2 - Gitea i Drone CI

**Opis:**

Przygotowano lokalne środowisko CI/CD z Gitea, serwerem Drone CI oraz Drone Runnerem. W Gitea utworzono repozytorium `drone-test` i aplikację OAuth2 do logowania w Drone. Następnie dodano plik `.drone.yml`, który uruchamiał dwa polecenia `echo` w kontenerze Alpine.

Podczas pierwszych prób wystąpił problem z adresem klonowania repozytorium. Po poprawieniu ustawienia adresu Gitea i ponownej synchronizacji wykonano poprawny build.

**Użyte polecenia:**

```bash
docker compose config -q
docker compose up -d
docker compose ps
docker compose logs --tail 20 drone-runner
docker compose down
```

**Wynik działania:**

Gitea i Drone CI zostały poprawnie połączone. Runner nawiązał komunikację z serwerem Drone, a trzeci build testowego pipeline zakończył się statusem `Success`.

**Screenshoty:**

![Wynik pipeline](screenshots/zad2.2.png)

*Rysunek 11. Pomyślne wykonanie testowego pipeline w Drone CI.*

### Zadanie 3 - Własna aplikacja wielokontenerowa

**Opis:**

Przygotowano prostą aplikację z trzema usługami: Flask, PostgreSQL i Redis. Utworzono pliki `app.py`, `requirements.txt`, `Dockerfile` i `docker-compose.yaml`. W konfiguracji dodano sieć `app-network`, dwa wolumeny (`postgres-data` i `redis-data`) oraz healthchecki dla wszystkich usług.

Następnie uruchomiono aplikację i sprawdzono jej działanie w przeglądarce.

**Użyte polecenia:**

```bash
docker compose config -q
docker compose up -d --build
docker compose ps
docker compose exec app python -c "import socket; print('PostgreSQL:', socket.gethostbyname('postgres')); print('Redis:', socket.gethostbyname('redis'))"
docker compose down
```

**Wynik działania:**

Wszystkie trzy kontenery uzyskały status `healthy`. Aplikacja Flask wyświetlała stronę pod adresem `http://localhost:5000`. Kontener aplikacji potrafił również odnaleźć PostgreSQL i Redis w sieci Docker.

**Screenshoty:**

![Trzy kontenery z healthcheckami](screenshots/zad3.1.png)

*Rysunek 12. Sprawdzenie trzech usług Docker Compose ze statusem healthy.*

![Strona Flask](screenshots/zad3.2.png)

*Rysunek 13. Działanie własnej aplikacji Flask w przeglądarce.*

## 5. Wnioski

Podczas laboratorium nauczyłam się korzystać z bardziej zaawansowanych funkcji Docker Compose, takich jak profile, dodatkowe pliki konfiguracyjne, skalowanie usług, monitoring i sekrety. Sprawdziłam też, jak połączyć Gitea z Drone CI i uruchomić prosty pipeline.