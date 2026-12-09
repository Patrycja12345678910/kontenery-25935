
# Laboratorium 7 - Konteneryzacja różnych typów aplikacji

**Przedmiot:** Aplikacje w środowisku kontenerowym  
**Temat:** Konteneryzacja aplikacji w różnych technologiach  
**Data wykonania:** 09.12.2026  
**Autor:** Patrycja Teska  
**Numer indeksu:** 25935  
**Grupa:** 235IC, A2

## 1. Cel laboratorium

Celem laboratorium było poznanie sposobów konteneryzacji aplikacji napisanych w różnych technologiach, takich jak Python, Node.js, Django, PHP, Java Spring Boot. Podczas ćwiczeń przygotowano własne pliki Dockerfile, uruchomiono przykładowe aplikacje i sprawdzono ich działanie.

Dodatkowo przeprowadzono optymalizację obrazu Docker oraz zapoznano się z dobrymi praktykami tworzenia plików Dockerfile i Docker Compose.

## 2. Wstęp teoretyczny

Docker umożliwia uruchamianie aplikacji w kontenerach, które zawierają kod programu oraz wszystkie zależności potrzebne do jego działania. Dzięki temu aplikacja może działać w podobny sposób na różnych komputerach i systemach.

Plik Dockerfile określa sposób budowania obrazu aplikacji. Zawiera między innymi informacje o obrazie bazowym, instalowanych zależnościach, katalogu roboczym i poleceniu uruchamiającym aplikację.

Docker Compose pozwala definiować i uruchamiać usługi za pomocą pliku YAML. Można w nim określić porty, sieci, wolumeny, zmienne środowiskowe oraz zależności między kontenerami.

Ważnym elementem konteneryzacji jest również optymalizacja obrazów. Można ją przeprowadzić przez zastosowanie lekkich obrazów bazowych, multi-stage build oraz ograniczenie liczby niepotrzebnych plików. Dobre praktyki obejmują także uruchamianie aplikacji jako użytkownik bez uprawnień root i sprawdzanie stanu kontenerów za pomocą healthchecków.

## 3. Przebieg ćwiczeń

### Ćwiczenie 1.1 - Python Flask

**Opis:**

Przygotowano prostą aplikację Flask służącą do zarządzania zadaniami. Utworzono pliki `app.py`, `requirements.txt`, `.dockerignore` oraz `Dockerfile`.

Aplikacja udostępniała stronę główną, endpoint do pobierania i dodawania zadań oraz endpoint `/health` służący do sprawdzania jej działania.

Następnie zbudowano obraz Docker, uruchomiono kontener i przetestowano aplikację za pomocą poleceń curl.

**Użyte polecenia:**

```bash
docker build -t task-api:v1 .
docker run -d --name task-api -p 5000:5000 task-api:v1

curl http://localhost:5000
curl -X POST http://localhost:5000/api/tasks -H "Content-Type: application/json" -d '{"title":"Nauczyć się Dockera"}'
curl http://localhost:5000/api/tasks

docker stop task-api && docker rm task-api
```

**Wynik działania:**

Udało się zbudować i uruchomić aplikację Flask. Endpointy odpowiadały poprawnie, a dodane zadanie było widoczne na liście zwracanej przez API.

**Screenshot:**

![Aplikacja Flask](Screenshots/1.1.png)

*Rysunek 1. Sprawdzenie działania aplikacji Flask i API zadań.*

### Ćwiczenie 2.1 - Node.js

**Opis:**

Wykorzystano przykładową aplikację Node.js z folderu `01-nodejs`. Sprawdzono zawartość pliku Dockerfile oraz pliku `index.html`, a następnie zbudowano obraz i uruchomiono kontener.

Po uruchomieniu sprawdzono odpowiedź aplikacji za pomocą curl.

**Użyte polecenia:**

```bash
cat Dockerfile
cat index.html

docker build -t node-app:v1 .
docker run -d --name node-app -p 3000:3000 node-app:v1

curl http://localhost:3000

docker stop node-app && docker rm node-app
```

**Wynik działania:**

Aplikacja została poprawnie uruchomiona w kontenerze. Po wysłaniu żądania HTTP otrzymano stronę z komunikatem „Hello world”.

**Screenshot:**

![Aplikacja Node.js](Screenshots/2.1.png)

*Rysunek 2. Uruchomienie przykładowej aplikacji Node.js.*

### Ćwiczenie 2.2 - Express.js

**Opis:**

Przygotowano własną prostą aplikację Express.js. Utworzono pliki `package.json`, `server.js` i `Dockerfile`.

Aplikacja udostępniała endpoint główny zwracający odpowiedź w formacie JSON oraz endpoint `/health`. Następnie zbudowano obraz i sprawdzono działanie aplikacji.

**Użyte polecenia:**

```bash
docker build -t express-app:v1 .
docker run -d --name express -p 3000:3000 express-app:v1

curl http://localhost:3000

docker stop express && docker rm express
```

**Wynik działania:**

Aplikacja Express.js została uruchomiona i poprawnie odpowiadała na żądania HTTP.

### Ćwiczenie 3.1 - Django

**Opis:**

Wykorzystano przykładowy projekt Django z folderu `04-django`. Sprawdzono jego pliki konfiguracyjne, a następnie uruchomiono aplikację przy użyciu Docker Compose.

Po uruchomieniu sprawdzono stan kontenerów i działanie aplikacji w przeglądarce internetowej.

**Użyte polecenia:**

```bash
cat Dockerfile
cat docker-compose.yaml
cat requirements.txt

docker compose up -d --build
docker compose ps

docker compose down
```

**Wynik działania:**

Udało się uruchomić aplikację Django. W przeglądarce wyświetlona została strona umożliwiająca sprawdzanie danych pogodowych.

**Screenshot:**

![Aplikacja Django](Screenshots/3.1.png)

*Rysunek 3. Działanie przykładowej aplikacji Django w przeglądarce.*


### Ćwiczenie 4.1 - PHP i MySQL

**Opis:**

Uruchomiono przykładową aplikację PHP korzystającą z bazy danych MySQL. Wykorzystano projekt z folderu `02-php-mysql`.

Sprawdzono konfigurację Docker Compose oraz kod pliku `index.php`. Następnie uruchomiono kontenery i przetestowano aplikację w przeglądarce.

Zmieniono port hosta z 8080 na 8086, ponieważ port 8080 był już wykorzystywany przez inną aplikację.

**Użyte polecenia:**

```bash
cat docker-compose.yaml
cat src/index.php

docker compose up -d
docker compose ps

docker compose down
```

**Wynik działania:**

Aplikacja PHP została poprawnie uruchomiona pod adresem `http://localhost:8086`. W przeglądarce wyświetlono stronę oraz informację potwierdzającą działanie połączenia z bazą danych.

**Screenshot:**

![Aplikacja PHP i MySQL](Screenshots/4.1.png)

*Rysunek 4. Działanie aplikacji PHP z bazą MySQL.*

### Ćwiczenie 5.1 - Java Spring Boot

**Opis:**

Wykorzystano przykładowy projekt Spring Boot z folderu `12-java-spring-boot`.

Sprawdzono pliki Dockerfile oraz Docker Compose, a następnie zbudowano i uruchomiono aplikację.

Ze względu na zajęty port 8080, tutaj też zmieniono port hosta na 8086. Po uruchomieniu sprawdzono logi aplikacji i endpoint `/api/todos`.

**Użyte polecenia:**

```bash
cat Dockerfile
cat docker-compose.yml

docker compose up -d --build
docker compose ps
docker compose logs

docker compose down
```

**Wynik działania:**

Aplikacja Spring Boot została uruchomiona poprawnie. W logach widoczne było zakończenie procesu uruchamiania serwera.

Endpoint `http://localhost:8086/api/todos` zwrócił pustą listę `[]`, ponieważ w bazie nie było jeszcze zapisanych zadań.

**Screenshot:**

![Aplikacja Spring Boot](Screenshots/5.1.png)

*Rysunek 5. Sprawdzenie działania aplikacji Spring Boot.*

### Ćwiczenie 6.1 - Go i multi-stage build

**Opis:**

Wykorzystano przykładową aplikację Go z folderu `06-msb`. Sprawdzono dwa pliki Dockerfile: `Dockerfile.single` i `Dockerfile.multi`.

Pierwszy obraz został zbudowany w jednym etapie, natomiast drugi z wykorzystaniem multi-stage build. Po zbudowaniu obu obrazów porównano ich rozmiary.

**Użyte polecenia:**

```bash
cat Dockerfile.single
cat Dockerfile.multi
cat main.go

docker build -t go-single -f Dockerfile.single .
docker build -t go-multi -f Dockerfile.multi .

docker images | grep go-
```

**Wynik działania:**

Udało się zbudować oba obrazy i porównać ich rozmiary:

- `go-single` – 445 MB,
- `go-multi` – 6,87 MB.


**Screenshot:**

![Porównanie obrazów Go](Screenshots/6.1.png)

*Rysunek 6. Porównanie rozmiarów obrazów Go zbudowanych w jednym i wielu etapach.*

## 4. Zadania samodzielne

### Zadanie 1 - Konteneryzacja własnego projektu

**Opis:**

Przygotowano prosty projekt Flask Task Manager API w folderze `zad1`. Wykorzystano pliki aplikacji Flask przygotowane podczas pierwszego ćwiczenia i dodano własny plik `docker-compose.yaml`.

W konfiguracji umieszczono usługę aplikacji, budowanie obrazu na podstawie Dockerfile oraz mapowanie portu 5000.

Następnie sprawdzono poprawność konfiguracji i uruchomiono aplikację.

**Użyte polecenia:**

```bash
docker compose up -d --build
docker compose ps

docker compose down
```

**Wynik działania:**

Aplikacja została poprawnie uruchomiona za pomocą Docker Compose. Strona Task Manager API była dostępna pod adresem `http://localhost:5000`.

**Screenshot:**

![Konteneryzacja Flask](Screenshots/zad1.1.png)

*Rysunek 7. Uruchomienie aplikacji Flask za pomocą Docker Compose.*

### Zadanie 2 - Optymalizacja Dockerfile

**Opis:**

Przeprowadzono optymalizację Dockerfile aplikacji Flask w folderze `zad2`.

Wykorzystano multi-stage build, który oddziela instalowanie zależności od uruchamiania aplikacji. Zastosowano lekki obraz bazowy `python:3.11-slim` oraz utworzono użytkownika bez uprawnień root.

Dodano również healthcheck sprawdzający endpoint `/health`.

Następnie zbudowano zoptymalizowany obraz, porównano jego rozmiar z oryginalnym i uruchomiono aplikację.

**Użyte polecenia:**

```bash
docker build -t flask-optimized:v1 .
docker images

docker run -d --name flask-optimized -p 5000:5000 flask-optimized:v1

curl http://localhost:5000
docker ps

docker stop flask-optimized && docker rm flask-optimized
```

**Wynik działania:**

Oryginalny obraz `task-api:v1` miał rozmiar 211 MB, natomiast zoptymalizowany `flask-optimized:v1` miał 195 MB.

Po uruchomieniu zoptymalizowanego kontenera aplikacja poprawnie odpowiadała na żądania HTTP, a Docker pokazywał status `healthy`.

**Screenshot:**

![Healthcheck zoptymalizowanej aplikacji](Screenshots/zad2.2.png)

*Rysunek 8. Działanie zoptymalizowanego obrazu Flask ze statusem healthy.*

### Zadanie 3 - Dobre praktyki Dockerfile i Docker Compose

**Opis:**

Przeanalizowano przykłady przygotowane z folderów `08-best-practices-dockerfile` oraz `09-best-practices-docker-compose`.

Porównano poprawny i niepoprawny sposób tworzenia plików Dockerfile. Zwrócono uwagę między innymi na stosowanie konkretnych wersji obrazów, multi-stage build, kopiowanie zależności przed kodem aplikacji oraz uruchamianie kontenerów bez uprawnień root.

Następnie przeanalizowano przykłady Docker Compose przedstawiające konfigurację healthchecków, polityki restartu, logowania, sieci i wolumenów.

Wybrane dobre praktyki zastosowano w projekcie Flask z zadania 1. Do pliku `docker-compose.yaml` dodano:

- healthcheck sprawdzający endpoint `/health`,
- `restart: unless-stopped`,
- konfigurację logowania ograniczającą wielkość plików logów do 10 MB i ich liczbę do trzech.

Po wprowadzeniu zmian sprawdzono konfigurację i uruchomiono aplikację.

**Użyte polecenia:**

```bash
cat Dockerfile.python-good
cat Dockerfile.python-bad
cat docker-compose.good.yaml
cat docker-compose.good2.yaml

docker compose config -q
docker compose up -d --build
docker compose ps

docker compose down
```

**Wynik działania:**

Po zastosowaniu dobrych praktyk konfiguracja Docker Compose była poprawna, a aplikacja Flask uruchomiła się bez błędów.

Kontener uzyskał status `healthy`, co potwierdziło prawidłowe działanie healthchecka.

**Screenshoty:**

![Dobre praktyki Docker Compose](Screenshots/zad3.1.png)

*Rysunek 9. Konfiguracja healthchecka, polityki restartu i logowania w Docker Compose.*

![Sprawdzenie healthchecka](Screenshots/zad3.2.png)

*Rysunek 10. Kontener Flask ze statusem healthy po zastosowaniu dobrych praktyk.*

## 5. Wnioski

Podczas laboratorium nauczyłam się konteneryzować aplikacje napisane w różnych technologiach, takich jak Flask, Node.js, Django, PHP, Spring Boot i Go. Przećwiczyłam tworzenie plików Dockerfile, budowanie obrazów oraz uruchamianie aplikacji za pomocą Dockera i Docker Compose.

Sprawdziłam również, jak multi-stage build wpływa na rozmiar obrazu. Największą różnicę zaobserwowałam w przykładzie aplikacji Go, gdzie obraz został zmniejszony z 445 MB do 6,87 MB.

