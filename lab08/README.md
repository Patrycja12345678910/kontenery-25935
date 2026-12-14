
# Laboratorium 8 - Bezpieczeństwo i optymalizacja Docker

**Przedmiot:** Aplikacje w środowisku kontenerowym  
**Temat:** Bezpieczeństwo i optymalizacja Docker  
**Data wykonania:** 13.12.2026  
**Autor:** Patrycja Teska  
**Numer indeksu:** 25935  
**Grupa:** 235IC, A2

## 1. Cel laboratorium

Celem laboratorium było poznanie sposobów zwiększania bezpieczeństwa kontenerów Docker oraz optymalizacji rozmiaru obrazów. Podczas ćwiczeń wykorzystano narzędzia Docker Scout, Trivy i Hadolint do analizy podatności i sprawdzania poprawności plików Dockerfile.

Porównano również różne obrazy bazowe Pythona, zastosowano multi-stage build, uruchamianie kontenerów jako użytkownik nie-root oraz ograniczenia dostępu do systemu plików i zasobów. Na końcu przeprowadzono audyt bezpieczeństwa za pomocą Docker Bench Security.

## 2. Wstęp teoretyczny

Docker umożliwia uruchamianie aplikacji w kontenerach, które korzystają ze wspólnego jądra systemu operacyjnego, ale mają odizolowane środowisko działania. W celu zwiększenia bezpieczeństwa należy odpowiednio konfigurować obrazy oraz ograniczać uprawnienia uruchamianych procesów.

Do wykrywania znanych podatności w obrazach Docker służą narzędzia Docker Scout i Trivy. Analizują one zainstalowane pakiety i wskazują potencjalne zagrożenia oznaczone identyfikatorami CVE. Podatności są dzielone na poziomy, takie jak LOW, MEDIUM, HIGH i CRITICAL.

Optymalizacja obrazów polega między innymi na wykorzystaniu mniejszych obrazów bazowych, np. slim lub alpine, ograniczeniu liczby instalowanych pakietów oraz zastosowaniu multi-stage build. Dzięki temu można zmniejszyć rozmiar końcowego obrazu.

Hadolint jest narzędziem służącym do analizy plików Dockerfile. Wykrywa błędy i niezalecane praktyki, np. stosowanie tagu latest, brak katalogu roboczego lub nieprawidłową instalację pakietów.

Bezpieczeństwo działających kontenerów można również zwiększyć przez uruchamianie aplikacji jako użytkownik nie-root, stosowanie systemu plików tylko do odczytu, ograniczenie pamięci RAM i CPU oraz usuwanie zbędnych capabilities.

Docker Bench Security pozwala natomiast przeprowadzić audyt konfiguracji Dockera i sprawdzić, czy środowisko spełnia wybrane zalecenia bezpieczeństwa.

## 3. Przebieg ćwiczeń

### Ćwiczenie 1.1 - Skanowanie podatności Docker Scout

**Opis:**

Przeprowadzono skanowanie oficjalnego obrazu Python 3.11 za pomocą Docker Scout. Następnie porównano trzy warianty obrazu: standardowy, slim oraz alpine.


**Użyte polecenia:**

```bash
docker scout cves python:3.11
docker scout quickview python:3.11

docker scout quickview python:3.11-slim
docker scout quickview python:3.11-alpine
```

**Wynik działania:**

Docker Scout wykrył podatności w analizowanych obrazach. Standardowy obraz `python:3.11` otrzymał ocenę E (28%), natomiast warianty slim i alpine otrzymały ocenę D (50%).

| Obraz | Health score | Spełnione zasady | Naprawialne Critical | Naprawialne High |
|---|---|---|---|---|
| python:3.11 | 28% (E) | 2/7 | 2 | 79 |
| python:3.11-slim | 50% (D) | 3/7 | 0 | 12 |
| python:3.11-alpine | 50% (D) | 3/7 | 1 | 20 |

W analizowanym przypadku najlepiej wypadł obraz `python:3.11-slim`, który miał najmniej podatności o wysokim i krytycznym poziomie z dostępnymi poprawkami.

**Screenshoty:**

![Docker Scout Python](Screenshots/1.1.1.png)

*Rysunek 1. Wynik skanowania obrazu python:3.11.*

![Docker Scout Slim](Screenshots/1.1.2.png)

*Rysunek 2. Wynik skanowania obrazu python:3.11-slim.*

![Docker Scout Alpine](Screenshots/1.1.3.png)

*Rysunek 3. Wynik skanowania obrazu python:3.11-alpine.*

### Ćwiczenie 1.2 - Trivy

**Opis:**

Wykorzystano narzędzie Trivy do skanowania obrazów `python:3.11-slim` oraz `python:3.11-alpine`.

Najpierw wykonano pełne skanowanie, a następnie ograniczono wyniki do podatności o poziomach HIGH i CRITICAL.


**Użyte polecenia:**

```bash
docker run --rm aquasec/trivy image python:3.11-slim
docker run --rm aquasec/trivy image --severity HIGH,CRITICAL python:3.11-slim
docker run --rm aquasec/trivy image python:3.11-alpine
```

**Wynik działania:**

Trivy poprawnie przeskanował oba obrazy i wyświetlił listę wykrytych podatności.

W sekcji pakietów Pythona dla obrazu slim wykryto 10 podatności: 2 HIGH, 6 MEDIUM i 2 LOW. Wynik ten dotyczył pakietów Pythona, a nie wszystkich pakietów systemowych obrazu.


**Screenshoty:**

![Trivy Slim](Screenshots/1.2.1.png)

*Rysunek 4. Wynik skanowania obrazu python:3.11-slim za pomocą Trivy.*

![Trivy Alpine](Screenshots/1.2.2.png)

*Rysunek 5. Wynik skanowania obrazu python:3.11-alpine za pomocą Trivy.*

### Ćwiczenie 2.1 - Porównanie rozmiarów obrazów bazowych

**Opis:**

Pobrano trzy warianty oficjalnego obrazu Pythona: standardowy, slim oraz alpine. Następnie sprawdzono ich rozmiary za pomocą polecenia docker images.

**Użyte polecenia:**

```bash
docker pull python:3.11
docker pull python:3.11-slim
docker pull python:3.11-alpine

docker images python --format "table {{.Tag}}\t{{.Size}}"
```

**Wynik działania:**

| Obraz | Rozmiar |
|---|---|
| python:3.11 | 1,63 GB |
| python:3.11-slim | 189 MB |
| python:3.11-alpine | 84,8 MB |

Największy był standardowy obraz Pythona, natomiast najmniejszy okazał się wariant alpine.

**Screenshot:**

![Porównanie obrazów Python](Screenshots/2.1.png)

*Rysunek 6. Porównanie rozmiarów trzech wariantów obrazu Python.*

### Ćwiczenie 2.2 - Optymalizacja Dockerfile krok po kroku

**Opis:**

Przygotowano prostą aplikację Flask oraz cztery wersje Dockerfile w folderze `optimize`.

Pierwsza wersja wykorzystywała pełny obraz Pythona i instalowała dodatkowe pakiety. Druga korzystała z obrazu slim oraz lepszego wykorzystania cache. Trzecia wykorzystywała alpine, użytkownika nie-root i healthcheck. Czwarta została przygotowana z wykorzystaniem multi-stage build.

Następnie zbudowano wszystkie obrazy i porównano ich rozmiary.

**Użyte polecenia:**

```bash
docker build -t opt:v1 -f Dockerfile.v1 .
docker build -t opt:v2 -f Dockerfile.v2 .
docker build -t opt:v3 -f Dockerfile.v3 .
docker build -t opt:v4 -f Dockerfile.v4 .

docker images opt --format "table {{.Tag}}\t{{.Size}}"
```

**Wynik działania:**

| Wersja | Rozmiar |
|---|---|
| opt:v1 | 1,75 GB |
| opt:v2 | 211 MB |
| opt:v3 | 108 MB |
| opt:v4 | 195 MB |

Najmniejszym obrazem okazał się `opt:v3`, który wykorzystywał Alpine. W porównaniu z `opt:v1` jego rozmiar był mniejszy o około 94%.

Wersja multi-stage również miała znacznie mniejszy rozmiar niż wersja początkowa, jednak w tym przypadku nie była najmniejsza ze wszystkich.

**Screenshot:**

![Optymalizacja obrazów](Screenshots/2.2.png)

*Rysunek 7. Porównanie rozmiarów czterech wersji obrazu Docker.*

### Ćwiczenie 3.1 - Analiza Dockerfile

**Opis:**

Utworzono plik `Dockerfile.bad`, który zawierał celowo niezalecane praktyki, takie jak korzystanie z tagu latest, brak WORKDIR oraz instalowanie pakietów bez odpowiedniej optymalizacji.

Następnie przeskanowano go za pomocą Hadolint i porównano wynik ze skanowaniem `Dockerfile.v3`.

**Użyte polecenia:**

```bash
docker run --rm -i hadolint/hadolint < Dockerfile.bad
docker run --rm -i hadolint/hadolint < Dockerfile.v3
```

**Wynik działania:**

Hadolint wykrył w pliku `Dockerfile.bad` wiele ostrzeżeń

W pliku `Dockerfile.v3` wykryto znacznie mniej problemów.

**Screenshoty:**

![Hadolint BAD](Screenshots/3.1.1.png)

*Rysunek 8. Ostrzeżenia wykryte przez Hadolint w Dockerfile.bad.*

![Hadolint V3](Screenshots/3.1.2.png)

*Rysunek 9. Wynik analizy Dockerfile.v3.*

### Ćwiczenie 3.2 - Naprawa ostrzeżeń

**Opis:**

Na podstawie wskazówek Hadolint przygotowano poprawioną wersję pliku pod nazwą `Dockerfile.fixed`.

Wprowadzono konkretną wersję obrazu bazowego, katalog roboczy WORKDIR, instalowanie zależności bez cache oraz uruchamianie aplikacji jako użytkownik nie-root.

Usunięto również niepotrzebne instalacje pakietów i zastosowano poprawny zapis CMD.


### Ćwiczenie 4.1 - Użytkownik nie-root

**Opis:**

Sprawdzono, z jakimi uprawnieniami uruchamiane są kontenery.

Najpierw uruchomiono oficjalny obraz Pythona, a następnie obraz `opt:v3`, w którym wcześniej skonfigurowano użytkownika nie-root.

**Użyte polecenia:**

```bash
docker run --rm python:3.11-slim python -c "import os; print(f'UID: {os.getuid()}, GID: {os.getgid()}')"

docker run --rm opt:v3 python -c "import os; print(f'UID: {os.getuid()}, GID: {os.getgid()}')"
```

**Wynik działania:**

| Obraz | UID | GID |
|---|---|---|
| python:3.11-slim | 0 | 0 |
| opt:v3 | 100 | 101 |

Oficjalny obraz uruchamiał proces jako root, natomiast w obrazie `opt:v3` zastosowano zwykłego użytkownika, co ograniczyło jego uprawnienia.

### Ćwiczenie 4.2 - Read-only filesystem

**Opis:**

Sprawdzono działanie kontenera z systemem plików tylko do odczytu.

Zastosowano opcję `--read-only` oraz tymczasowy system plików `tmpfs` dla katalogu `/tmp`.

**Użyte polecenia:**

```bash
docker run --rm --read-only --tmpfs /tmp nginx:alpine sh -c "echo test > /tmp/ok.txt && echo 'tmpfs OK' && echo test > /var/fail.txt" 2>&1 || true
```

**Wynik działania:**

```text
tmpfs OK
sh: can't create /var/fail.txt: Read-only file system
```

Zapis do `/tmp` zakończył się powodzeniem, natomiast próba utworzenia pliku w katalogu `/var` została zablokowana.

### Ćwiczenie 4.3 - Ograniczenia zasobów

**Opis:**

Przetestowano ograniczanie pamięci RAM i wykorzystania procesora przez kontenery Docker.

Najpierw uruchomiono kontener Pythona z limitem 64 MB pamięci i wykonano próbę przydzielenia 100 MB. Następnie uruchomiono kontener Ubuntu z limitem połowy jednego rdzenia CPU.

**Użyte polecenia:**

```bash
docker run --rm --memory=64m python:3.11-slim python -c "
import sys
print(f'Memory limit test')
try:
    data = bytearray(100 * 1024 * 1024)  # 100MB
except MemoryError:
    print('MemoryError — limit działa!')
"
```

```bash
docker run -d --name cpu-test --cpus=0.5 ubuntu bash -c "while true; do :; done"
docker stats --no-stream cpu-test
docker stop cpu-test && docker rm cpu-test
```

**Wynik działania:**

Podczas testu pamięci wyświetlono komunikat `Memory limit test`, jednak nie pojawił się komunikat `MemoryError`. Na podstawie samego wyniku nie można było jednoznacznie ustalić sposobu zakończenia procesu.

W teście CPU odnotowano wykorzystanie procesora na poziomie około 52,55%, co odpowiadało ustawionemu ograniczeniu do połowy jednego rdzenia.

**Screenshot:**

![Ograniczenia CPU](Screenshots/4.3.png)

*Rysunek 11. Sprawdzenie wykorzystania zasobów kontenera z limitem CPU.*


### Ćwiczenie 5.1 - Dobre praktyki Dockerfile

**Opis:**

Przeanalizowano przykłady z folderu `08-best-practices-dockerfile`.

Porównano niepoprawny plik Dockerfile z przykładami wykorzystującymi dobre praktyki, takie jak konkretne wersje obrazów, multi-stage build, użytkownik nie-root i lepsze wykorzystanie cache.

**Użyte polecenia:**

```bash
cat Dockerfile.python-bad
cat Dockerfile.python-good
cat Dockerfile.node-good
```

**Wynik działania:**

| Zła praktyka | Dobra praktyka |
|---|---|
| FROM python:latest | Konkretna wersja obrazu, np. python:3.12-slim |
| Kopiowanie wszystkich plików na początku | Najpierw kopiowanie zależności |
| Instalowanie zbędnych pakietów | Instalowanie tylko potrzebnych pakietów |
| Uruchamianie jako root | Użytkownik nie-root |
| Jeden etap budowania | Multi-stage build |
| Brak optymalizacji cache | Ograniczenie zbędnych plików i lepszy cache |

Analiza pokazała, jak poprawne przygotowanie Dockerfile może wpłynąć na bezpieczeństwo i rozmiar obrazu.

**Screenshot:**

![Dobre praktyki Dockerfile](Screenshots/5.1.png)

*Rysunek 12. Analiza niezalecanych praktyk w pliku Dockerfile.python-bad.*

### Ćwiczenie 5.2 - Dobre praktyki Docker Compose

**Opis:**

Przeanalizowano przykłady z folderu `09-best-practices-docker-compose`.

Porównano pliki przedstawiające niezalecane sposoby konfiguracji z przykładami zawierającymi dobre praktyki.

Zwrócono uwagę między innymi na konfigurację healthchecków, polityki restartu, logowania, sieci, wolumenów i zmiennych środowiskowych.

**Użyte polecenia:**

```bash
cat docker-compose.bad.yaml
cat docker-compose.good.yaml
cat docker-compose.good2.yaml
```

**Wynik działania:**

Zauważono, że poprawna konfiguracja Docker Compose pozwala ograniczać uprawnienia usług, oddzielać kontenery za pomocą sieci i kontrolować ich działanie.

W przykładach dobrych praktyk wykorzystano również healthchecki, ograniczenie rozmiaru logów i zmienne środowiskowe.

**Screenshot:**

![Dobre praktyki Compose](Screenshots/5.2.png)

*Rysunek 13. Analiza dobrych i złych praktyk Docker Compose.*

### Ćwiczenie 6.1 - Docker Bench Security

**Opis:**

Przeprowadzono audyt bezpieczeństwa środowiska Docker za pomocą narzędzia Docker Bench Security.


**Użyte polecenie:**

```bash
docker run --rm --net host --pid host \
  --userns host --cap-add audit_control \
  -v /var/lib:/var/lib:ro \
  -v /var/run/docker.sock:/var/run/docker.sock:ro \
  -v /etc:/etc:ro \
  docker/docker-bench-security
```

**Wynik działania:**

W raporcie pojawiły się komunikaty PASS, WARN i INFO.

Audyt pokazał informacje o liczbie obrazów i kontenerów znajdujących się w środowisku.

**Screenshot:**

![Docker Bench Security](Screenshots/6.1.png)

*Rysunek 14. Wynik audytu bezpieczeństwa Docker Bench Security.*

## 4. Zadania samodzielne

### Zadanie 1 - Optymalizacja własnego obrazu

**Opis:**

Wykorzystano aplikację Flask Task Manager API przygotowaną w laboratorium 7. Skopiowano pliki aplikacji do folderu `zad1` i zbudowano oryginalny obraz `zad1-before:v1`.

Następnie przygotowano plik `Dockerfile.optimized`, w którym zastosowano mniejszy obraz bazowy `python:3.11-alpine` oraz ograniczono kopiowanie plików do potrzebnych elementów aplikacji.

Zachowano uruchamianie aplikacji jako użytkownik nie-root i sprawdzanie stanu przez healthcheck.

**Użyte polecenia:**

```bash
docker build -t zad1-before:v1 .
docker images zad1-before

docker build -t zad1-after:v1 -f Dockerfile.optimized .

docker images --format "table {{.Repository}}\t{{.Tag}}\t{{.Size}}" | grep zad1-

docker run -d --name zad1-test -p 5000:5000 zad1-after:v1
curl http://localhost:5000
docker ps

docker stop zad1-test && docker rm zad1-test
```

**Wynik działania:**

| Obraz | Rozmiar |
|---|---|
| zad1-before:v1 | 211 MB |
| zad1-after:v1 | 108 MB |

Rozmiar obrazu udało się zmniejszyć o 103 MB.

Po optymalizacji aplikacja nadal poprawnie odpowiadała na żądania HTTP, a kontener uzyskał status healthy.

**Screenshoty:**

![Porównanie własnych obrazów](Screenshots/zad1.1.png)

*Rysunek 15. Porównanie rozmiarów obrazu Flask przed optymalizacją i po niej.*

![Healthcheck Flask](Screenshots/zad1.2.png)

*Rysunek 16. Działanie zoptymalizowanej aplikacji Flask ze statusem healthy.*

### Zadanie 2 - Bezpieczny Dockerfile

**Opis:**

Przygotowano osobny projekt Flask w folderze `zad2` z plikiem Dockerfile spełniającym wymagania dotyczące bezpieczeństwa i optymalizacji.

Zastosowano konkretny tag obrazu bazowego, multi-stage build, użytkownika nie-root, healthcheck oraz plik `.dockerignore`.

Następnie zbudowano obraz `zad2-secure:v1`, sprawdzono identyfikator użytkownika i przetestowano uruchomienie aplikacji.

**Użyte polecenia:**

```bash
cat .dockerignore

docker build -t zad2-secure:v1 .

docker run --rm zad2-secure:v1 python -c "import os; print(f'UID: {os.getuid()}, GID: {os.getgid()}')"

docker run -d --name zad2-test -p 5000:5000 zad2-secure:v1

curl http://localhost:5000
docker ps

docker stop zad2-test && docker rm zad2-test
```

**Wynik działania:**

Aplikacja została poprawnie zbudowana i uruchomiona.

Sprawdzono, że działa jako użytkownik nie-root:

```text
UID: 10001, GID: 10001
```

Aplikacja odpowiadała na żądania HTTP, a Docker pokazywał status healthy.

**Screenshot:**

![Bezpieczny kontener Flask](Screenshots/zad2.1.png)

*Rysunek 17. Działanie bezpiecznej aplikacji Flask ze statusem healthy.*

### Zadanie 3 - Skanowanie projektu

**Opis:**

Przeprowadzono skanowanie trzech różnych obrazów Docker za pomocą Trivy:

- oficjalnego obrazu `python:3.11-slim`,
- własnego obrazu `zad2-secure:v1`,
- obrazu społecznościowego `aquasec/trivy:latest`.

Skanowanie ograniczono do podatności HIGH i CRITICAL.

Przy próbie skanowania własnego obrazu wystąpił problem z jego odnalezieniem przez Trivy. Rozwiązano go przez udostępnienie kontenerowi narzędzia gniazda Docker.

**Użyte polecenia:**

```bash
docker run --rm aquasec/trivy image --severity HIGH,CRITICAL python:3.11-slim

docker run --rm aquasec/trivy image --severity HIGH,CRITICAL zad2-secure:v1
```

Po wystąpieniu problemu z dostępem do lokalnego obrazu zastosowano polecenie:

```bash
MSYS_NO_PATHCONV=1 docker run --rm \
  -v /var/run/docker.sock:/var/run/docker.sock:ro \
  aquasec/trivy image --severity HIGH,CRITICAL zad2-secure:v1
```

Następnie przeskanowano obraz społecznościowy:

```bash
docker run --rm aquasec/trivy image --severity HIGH,CRITICAL aquasec/trivy:latest
```

**Wynik działania:**

W pokazanych podsumowaniach skanowania uzyskano następujące wyniki:

| Obraz | Sekcja | HIGH | CRITICAL |
|---|---|---|---|
| python:3.11-slim | Python (python-pkg) | 2 | 0 |
| zad2-secure:v1 | Python (python-pkg) | 2 | 0 |
| aquasec/trivy:latest | Alpine 3.24.3 | 2 | 0 |

Wyniki dotyczą wskazanych sekcji raportu Trivy i nie oznaczają całkowitej liczby podatności we wszystkich pakietach obrazów.

**Proponowane poprawki:**

W celu ograniczenia podatności można regularnie aktualizować obrazy bazowe i zależności aplikacji, usuwać niepotrzebne pakiety oraz ponownie skanować obrazy po wprowadzeniu zmian.

Warto stosować konkretne wersje obrazów i ograniczać uprawnienia kontenerów.

**Screenshoty:**

![Trivy obraz oficjalny](Screenshots/zad3.1.png)

*Rysunek 18. Wynik skanowania pakietów Pythona w oficjalnym obrazie python:3.11-slim.*

![Trivy obraz własny](Screenshots/zad3.2.png)

*Rysunek 19. Wynik skanowania pakietów Pythona we własnym obrazie zad2-secure:v1.*

![Trivy obraz społecznościowy](Screenshots/zad3.3.png)

*Rysunek 20. Wynik skanowania obrazu społecznościowego aquasec/trivy:latest.*

## 5. Wnioski

Podczas laboratorium nauczyłam się korzystać z narzędzi Docker Scout, Trivy i Hadolint do analizy bezpieczeństwa obrazów Docker oraz wykrywania niezalecanych praktyk.

Sprawdziłam również, jak wybór obrazu bazowego wpływa na rozmiar końcowego obrazu. Największą różnicę zaobserwowałam podczas porównywania standardowego obrazu Pythona z wariantem alpine.

W zadaniach samodzielnych zoptymalizowałam własny obraz Flask, zmniejszając jego rozmiar z 211 MB do 108 MB. Przygotowałam też bezpieczny Dockerfile wykorzystujący multi-stage build, użytkownika nie-root i healthcheck.

Dzięki ćwiczeniom z ograniczaniem uprawnień, systemem plików tylko do odczytu oraz limitami zasobów lepiej zrozumiałam, jak można zabezpieczać działające kontenery.
