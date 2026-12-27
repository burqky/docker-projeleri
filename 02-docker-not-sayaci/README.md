# Docker Not Panosu & Canlı Ziyaret Sayacı

Python Flask ve Redis servislerini özel bir Docker ağı (`not_agi`) ve kalıcı depolama (`redis_data`) ile birleştiren iki servisli Docker Compose uygulaması.

## Mimari ve Servisler

| Servis | Teknoloji | Port | Öne Çıkan Özellikler |
| :--- | :--- | :--- | :--- |
| **web** | Python Flask (`3.11-slim`) | `5050:5000` | Koyu temalı web arayüzü, `REDIS_HOST` ortam değişkeni |
| **redis** | Redis (`7-alpine`) | Dahili (`6379`) | Dış erişime kapalı (ağ izolasyonu), Named Volume (`redis_data`) ile kalıcı AOF depolama |

## Kurulum ve Çalıştırma

~~~bash
docker compose up -d --build
~~~

Uygulamayı tarayıcıda açmak için: `http://localhost:5050`

### Ağ İzolasyonu Kontrolü
Dışarıdan (ana makineden) Redis portuna erişilemezken, `web` konteynerinin içinden özel ağ üzerinden erişimi doğrulamak için:
~~~bash
docker compose exec web python -c "import redis; print(redis.Redis(host='redis', port=6379).ping())"
~~~

### Durdurma
~~~bash
docker compose down
~~~
