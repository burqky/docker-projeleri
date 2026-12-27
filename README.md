# Docker Projeleri

Docker temelleri, çoklu konteyner mimarisi, ağ izolasyonu, kalıcı depolama (Volume / Bind Mount) ve Multi-Stage Build pratiklerini içeren çalışma reposu.

## Projeler

1. **[01-docker-devops-lab](./01-docker-devops-lab)**
   * **Servisler:** Nginx, Python Flask API, MySQL 8.0, Go (Multi-Stage Build)
   * **Öne Çıkanlar:** Çoklu konteyner orkestrasyonu, root dışı kullanıcı (`appuser`), Named Volume (`db_data`) ve düşük boyutlu Go imajı.

2. **[02-docker-not-sayaci](./02-docker-not-sayaci)**
   * **Servisler:** Python Flask, Redis 7
   * **Öne Çıkanlar:** Port yönlendirme (`5050:5000`), dış erişime kapalı Redis ağ izolasyonu ve kalıcı depolama (`redis_data`).

## Çalıştırma

İstediğiniz projenin klasörüne girip Docker Compose ile başlatabilirsiniz:

~~~bash
cd 01-docker-devops-lab   # veya cd 02-docker-not-sayaci
docker compose up -d --build
~~~
