# Docker DevOps Lab

Nginx, Python Flask API, MySQL ve Go (Multi-Stage Build) servislerini tek bir ağ üzerinde birleştiren çoklu konteyner (Docker Compose) projesi.

## Mimari ve Servisler

| Servis | Teknoloji | Port | Öne Çıkan Docker Özellikleri |
| :--- | :--- | :--- | :--- |
| **web** | Nginx (`nginx:alpine`) | `8080:80` | Özel `nginx.conf` ve Bind Mount |
| **api** | Python Flask (`3.11-slim`) | `5000:5000` | Root dışı kullanıcı (`appuser`), ENV değişkenleri, katman önbelleği |
| **db** | MySQL (`8.0`) | Dahili (`3306`) | Named Volume (`db_data`) ile kalıcı depolama |
| **healthcheck** | Go (`1.21` -> `alpine`) | `8081:8081` | Multi-Stage Build ile düşük imaj boyutu |

## Kurulum ve Çalıştırma

~~~bash
docker compose up -d --build
~~~

### Test Adresleri
* **Web Arayüzü:** `http://localhost:8080`
* **API Karşılama:** `http://localhost:5000`
* **API & Veritabanı Durumu:** `http://localhost:5000/durum`
* **Go Servisi:** `http://localhost:8081`

### Durdurma
~~~bash
docker compose down
~~~
