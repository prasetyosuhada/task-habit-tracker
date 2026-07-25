# System Architecture: Task & Habit Tracker

**Versi:** 0.1
**Tanggal:** 25 Juli 2026
**Status:** Draft

---

## 1. Tujuan Dokumen

Dokumen ini menjelaskan arsitektur sistem untuk aplikasi Task & Habit Tracker MVP. Tujuannya adalah menjadi acuan implementasi yang jelas bagi tim pengembang agar pengembangan backend, frontend, dan integrasi database dapat berjalan konsisten dan terarah.

---

## 2. Tujuan Sistem

Aplikasi ini dirancang untuk membantu single user dalam:
- mengelola task satu kali dengan deadline dan prioritas,
- mengelola habit yang di-track secara harian atau mingguan,
- melihat ringkasan progres harian/mingguan melalui dashboard sederhana.

Target MVP adalah aplikasi yang ringan, cepat dikembangkan, dan dapat dijalankan di lingkungan lokal dengan Docker Compose.

---

## 3. Batasan MVP

Fitur yang termasuk dalam MVP:
- CRUD task
- CRUD habit
- check-in habit per hari
- streak habit
- dashboard ringkasan sederhana
- navigasi dasar: Dashboard, Tasks, Habits

Fitur yang tidak termasuk di MVP:
- autentikasi multi-user
- notifikasi
- sharing/collaboration
- fitur advanced habit numeric target

---

## 4. Prinsip Arsitektur

Arsitektur yang dipilih didesain agar:
- sederhana untuk dipahami dan dikembangkan bertahap,
- cocok untuk single-user local deployment,
- memisahkan logika bisnis dari API dan UI,
- mudah diuji secara modular.

Prinsip utama:
- backend bertanggung jawab atas validasi, bisnis logic, dan akses data,
- frontend hanya menangani presentasi dan interaksi user,
- database menyimpan data utama dan histori habit log,
- integrasi dilakukan melalui REST API.

---

## 5. Arsitektur Umum

### 5.1 Komponen Utama

Aplikasi terdiri dari 4 lapisan utama:

1. Frontend
   - dibangun dengan React + Vite
   - menangani UI halaman Dashboard, Tasks, dan Habits
   - berkomunikasi dengan backend melalui HTTP API

2. Backend API
   - dibangun dengan FastAPI
   - menyediakan endpoint REST untuk task, habit, log habit, dan dashboard
   - menangani validasi dan logika bisnis

3. Database
   - PostgreSQL
   - menyimpan data task, habit, dan habit log

4. Container Runtime
   - Docker Compose untuk menjalankan backend, frontend, dan database secara lokal

### 5.2 Diagram Arsitektur Tingkat Tinggi

```text
+--------------------+        HTTP/JSON        +----------------------+
|                    | <--------------------> |                      |
| React + Vite       |                        | FastAPI Backend      |
| Frontend           |                        | API Service          |
|                    |                        |                      |
+---------+----------+                        +----------+-----------+
          |                                               |
          |                                               |
          v                                               v
   User Interaction                                SQLAlchemy / PostgreSQL
                                                      Database
```

---

## 6. Responsibilitas Setiap Komponen

### 6.1 Frontend

Frontend bertugas untuk:
- menampilkan halaman dashboard, task list, dan habit list,
- mengirim request CRUD ke backend,
- menampilkan loading, error state, dan empty state,
- mengelola form create/update,
- menampilkan chart sederhana untuk progress weekly.

Rencana struktur frontend:
- src/pages
  - DashboardPage
  - TasksPage
  - HabitsPage
- src/components
  - TaskForm
  - TaskList
  - HabitForm
  - HabitCard
  - HabitCalendar
  - DashboardSummary
  - ChartCard
- src/api
  - taskApi
  - habitApi
  - dashboardApi
- src/types
  - model types untuk task, habit, log, dashboard summary

### 6.2 Backend

Backend bertugas untuk:
- menerima request REST API,
- memvalidasi input user,
- menjalankan logika bisnis seperti streak habit,
- mengakses database melalui ORM,
- mengembalikan response yang konsisten.

Rencana struktur backend:
- app/main.py
- app/config.py
- app/db.py
- app/models/
- app/schemas/
- app/api/
- app/services/
- app/crud/

### 6.3 Database

Database menyimpan data utama:
- tasks
- habits
- habit_logs

Database dipilih karena kebutuhan relasional, pencarian sederhana, dan dukungan ORM yang baik.

---

## 7. Alur Sistem Utama

### 7.1 Alur CRUD Task

1. User membuka halaman Tasks.
2. Frontend memanggil endpoint task API.
3. Backend menerima request, memvalidasi input, lalu menyimpan data ke database.
4. Backend mengembalikan data task yang baru dibuat/diupdate.
5. Frontend memperbarui daftar task di UI.

### 7.2 Alur CRUD Habit

1. User membuka halaman Habits.
2. Frontend memanggil endpoint habit API.
3. Backend menyimpan habit dan mengembalikan detail habit.
4. Untuk check-in habit, frontend memanggil endpoint check-in.
5. Backend mencatat log untuk tanggal tertentu dan menghitung streak jika diperlukan.

### 7.3 Alur Dashboard

1. Frontend memanggil endpoint dashboard summary.
2. Backend mengambil data task yang jatuh tempo hari ini/minggu ini.
3. Backend mengambil habit yang belum check-in hari ini.
4. Backend menghitung data chart weekly.
5. Frontend menampilkan ringkasan dalam bentuk card dan chart sederhana.

---

## 8. Struktur Data Inti

### 8.1 Task

Atribut utama:
- id
- title
- description
- category
- priority
- status
- deadline
- created_at
- updated_at

### 8.2 Habit

Atribut utama:
- id
- name
- description
- frequency_type
- custom_days
- color
- created_at
- updated_at

### 8.3 HabitLog

Atribut utama:
- id
- habit_id
- date
- completed
- created_at

### 8.4 Relasi

- satu Habit memiliki banyak HabitLog
- Task tidak memiliki relasi ke tabel lain di MVP

---

## 9. API Boundary

Backend menyediakan endpoint REST utama sebagai berikut:

### Tasks
- GET /api/tasks
- POST /api/tasks
- GET /api/tasks/{id}
- PUT /api/tasks/{id}
- DELETE /api/tasks/{id}
- PATCH /api/tasks/{id}/status

### Habits
- GET /api/habits
- POST /api/habits
- GET /api/habits/{id}
- PUT /api/habits/{id}
- DELETE /api/habits/{id}

### Habit Logs
- POST /api/habits/{id}/checkin
- GET /api/habits/{id}/logs

### Dashboard
- GET /api/dashboard/summary

### Catatan API
- response format harus konsisten,
- error response harus menggunakan struktur yang jelas,
- input validation dilakukan di backend,
- filter dan sort dilakukan di backend saat query request masuk.

---

## 10. Arsitektur Backend Detail

### 10.1 Layer Backend

Backend disarankan dibagi menjadi lapisan berikut:

- Router layer
  - menangani endpoint dan request/response
- Service layer
  - berisi logika bisnis utama
- CRUD layer
  - berisi operasi data ke database
- Model layer
  - definisi ORM model
- Schema layer
  - definisi request/response payload

### 10.2 Alur Pemrosesan Request

1. Request masuk ke router.
2. Router memvalidasi payload menggunakan schema.
3. Router memanggil service layer.
4. Service layer mengakses repository/crud layer.
5. Data disimpan/diambil dari database.
6. Response dikembalikan ke frontend.

Ini menjaga kode tetap rapi dan memudahkan testing.

---

## 11. Arsitektur Frontend Detail

Frontend sebaiknya menggunakan pendekatan modular:
- halaman terpisah per fitur,
- komponen kecil dan reusable,
- state management sederhana, cukup bisa memakai React state atau custom hooks,
- pemisahan API client agar komponen tidak langsung berkomunikasi dengan fetch/remove logic.

### 11.1 Alur UI

- Dashboard menampilkan ringkasan cepat.
- Tasks page menampilkan daftar task dan form CRUD.
- Habits page menampilkan daftar habit, check-in UI, dan kalender ringkas.

### 11.2 UI State

Frontend perlu menangani minimal:
- loading state
- error state
- empty state
- optimistic update untuk toggle quick action (opsional)

---

## 12. Deployment dan Environment

### 12.1 Lingkungan Lokal

Aplikasi dijalankan melalui Docker Compose dengan service:
- db
- backend
- frontend

### 12.2 Variabel Environment

Backend membutuhkan variabel seperti:
- DATABASE_URL
- POSTGRES_DB
- POSTGRES_USER
- POSTGRES_PASSWORD

Frontend cukup menggunakan endpoint API backend yang tersedia di environment.

### 12.3 Jalur Eksekusi Lokal

- docker compose up --build
- backend dijalankan via uvicorn
- frontend dijalankan via Vite dev server

---

## 13. Keputusan Teknis yang Direkomendasikan

- Backend: FastAPI
- ORM: SQLAlchemy async (atau sync jika lebih sederhana untuk MVP)
- Database: PostgreSQL
- Frontend: React + Vite
- Styling: CSS sederhana atau component-based styling
- Chart: Recharts
- Container: Docker Compose
- Migration: Alembic

Jika ingin mempermudah implementasi awal, backend dapat memakai SQLAlchemy sync terlebih dahulu, lalu ditingkatkan ke async jika dibutuhkan.

---

## 14. Panduan Implementasi Bertahap

Agar implementasi berjalan efisien, pengembangan dapat dilakukan secara bertahap sebagai berikut:

1. Setup project dan container
2. Setup database dan migrasi awal
3. Implementasi backend untuk task API
4. Implementasi backend untuk habit API
5. Implementasi halaman task di frontend
6. Implementasi halaman habit di frontend
7. Implementasi dashboard summary
8. Polishing UI dan handling error

Prioritas utama adalah membangun fitur inti MVP terlebih dahulu sebelum menambah polish atau fitur tambahan.

---

## 15. Kesimpulan

Arsitektur yang disarankan untuk MVP adalah arsitektur sederhana berbasis web full-stack dengan:
- frontend React untuk UI,
- backend FastAPI untuk API dan logika bisnis,
- PostgreSQL untuk penyimpanan data,
- Docker Compose untuk eksekusi lokal.

Arsitektur ini cukup ringan untuk MVP, namun tetap terstruktur sehingga bisa dikembangkan lebih lanjut di masa depan.
