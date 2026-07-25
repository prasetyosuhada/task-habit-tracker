# PRD: Task & Habit Tracker

**Versi:** 0.1
**Tanggal:** 25 Juli 2026
**Status:** Draft

---

## 1. Ringkasan

Aplikasi web sederhana untuk mengelola dua jenis hal: **task** (tugas satu-kali dengan deadline) dan **habit** (kebiasaan berulang yang di-track secara harian/mingguan). Dibangun untuk pemakaian personal, dengan fokus MVP yang ramping agar cepat selesai dan mudah dikembangkan bertahap.

## 2. Problem Statement

Kebutuhan pribadi untuk:
- Mencatat tugas dengan deadline & prioritas di satu tempat, tanpa fitur berlebihan seperti aplikasi task manager komersial.
- Membangun konsistensi kebiasaan (habit) dengan visualisasi streak yang memotivasi.
- Melihat progress mingguan secara sekilas tanpa perlu buka banyak menu.

## 3. Target User

Single-user (personal use). Tidak ada kebutuhan multi-tenant atau kolaborasi tim di MVP.

## 4. Tujuan & Success Criteria

- User bisa CRUD task dan habit dengan lancar dari UI.
- User bisa check-in habit harian dan melihat streak berjalan.
- User bisa melihat ringkasan progress mingguan dalam bentuk chart sederhana.
- Aplikasi berjalan stabil di local Docker Compose environment.

---

## 5. Core Features (MVP)

### 5.1 Task Management
- Create, read, update, delete task
- Field: judul, deskripsi (opsional), kategori, prioritas (low/medium/high), deadline, status (todo/in_progress/done)
- Filter task berdasarkan status, kategori, dan prioritas
- Sort berdasarkan deadline atau prioritas
- Tandai task sebagai selesai (quick toggle)

### 5.2 Habit Management
- Create, read, update, delete habit
- Field: nama habit, deskripsi (opsional), frekuensi target (daily/weekly/custom hari-hari tertentu), warna/label (opsional untuk UI)
- Check-in habit per hari (mark done / undone untuk hari tertentu)
- Hitung streak berjalan (consecutive days/weeks tercapai) dan longest streak
- Tampilan kalender/grid mingguan per habit (mirip GitHub contribution graph versi kecil)

### 5.3 Dashboard / Overview
- Ringkasan task yang jatuh tempo hari ini & minggu ini
- Ringkasan habit yang belum di-check-in hari ini
- Chart progress mingguan sederhana (jumlah task selesai per hari, completion rate habit per minggu)

### 5.4 Basic Navigation
- Halaman: Dashboard, Tasks, Habits
- Tidak perlu autentikasi multi-user di MVP (single-user, opsional password gate sederhana)

---

## 6. Nice to Have (Post-MVP)

- Notifikasi/reminder (browser notification atau email)
- Tag/label custom untuk task
- Sub-task / checklist di dalam task
- Export data ke CSV
- Dark mode
- Habit dengan target numerik (misal "minum air 8 gelas") bukan cuma binary done/undone
- Multi-user dengan autentikasi penuh (JWT/session)

---

## 7. Data Model (Draft Kasar)

```
Task
- id
- title
- description (nullable)
- category
- priority (enum: low, medium, high)
- status (enum: todo, in_progress, done)
- deadline (nullable, datetime)
- created_at
- updated_at

Habit
- id
- name
- description (nullable)
- frequency_type (enum: daily, weekly, custom)
- custom_days (nullable, e.g. ["mon", "wed", "fri"])
- color (nullable)
- created_at
- updated_at

HabitLog
- id
- habit_id (FK -> Habit)
- date
- completed (boolean)
- created_at
```

Catatan: `HabitLog` dipisah dari `Habit` supaya query streak & kalender lebih gampang (satu row per hari per habit).

---

## 8. API Contract (Garis Besar)

```
Tasks
GET    /api/tasks              -> list task (support query filter: status, category, priority, sort)
POST   /api/tasks              -> create task
GET    /api/tasks/{id}         -> detail task
PUT    /api/tasks/{id}         -> update task
DELETE /api/tasks/{id}         -> delete task
PATCH  /api/tasks/{id}/status  -> quick update status

Habits
GET    /api/habits             -> list habit
POST   /api/habits             -> create habit
GET    /api/habits/{id}        -> detail habit (termasuk log & streak info)
PUT    /api/habits/{id}        -> update habit
DELETE /api/habits/{id}        -> delete habit

Habit Logs
POST   /api/habits/{id}/checkin        -> check-in untuk tanggal tertentu (body: date, completed)
GET    /api/habits/{id}/logs           -> ambil log dalam rentang tanggal (query: start_date, end_date)

Dashboard
GET    /api/dashboard/summary          -> ringkasan task due + habit belum checkin + data chart mingguan
```

---

## 9. Tech Stack

Konsisten dengan setup yang sudah dipakai di project reconai:

- **Backend:** FastAPI + `uv` untuk dependency management, `uvicorn` sebagai ASGI server
- **Database:** PostgreSQL
- **Frontend:** React + Vite
- **Containerization:** Docker Compose (service: db, backend, frontend)
- **ORM:** SQLAlchemy (async) + Alembic untuk migration — *usulan, sesuaikan kalau ada preferensi lain*
- **Chart library FE:** Recharts (untuk dashboard progress mingguan)

## 10. Struktur Project (Usulan)

```
task-habit-tracker/
├── docker-compose.yml
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── routers/
│   │   ├── crud/
│   │   └── db.py
│   ├── alembic/
│   └── pyproject.toml
└── frontend/
    ├── src/
    │   ├── pages/
    │   ├── components/
    │   ├── api/
    │   └── App.jsx
    └── vite.config.js
```

---

## 11. Out of Scope (MVP)

- Multi-user & autentikasi penuh
- Notifikasi/reminder
- Mobile app native
- Kolaborasi/sharing task atau habit ke user lain
- Integrasi kalender eksternal (Google Calendar, dsb)

---

## 12. Open Questions

- Apakah butuh password gate sederhana untuk MVP, atau app di-deploy hanya untuk akses local/private?
- Untuk streak habit, apakah "miss satu hari" langsung reset streak ke 0, atau ada toleransi (misal grace period)?
- Untuk task recurring vs habit — apakah ada kebutuhan task yang berulang juga (bukan cuma habit), atau cukup dipisah dua konsep ini?

---

## 13. Milestone Breakdown (Rekomendasi Implementasi)

1. **Setup:** Docker Compose skeleton (db + backend + frontend), migrasi awal
2. **Backend Task API:** CRUD task + filter/sort
3. **Backend Habit API:** CRUD habit + check-in + query log
4. **Frontend Task Page:** list, create, edit, delete, filter UI
5. **Frontend Habit Page:** list, create, edit, delete, calendar/grid check-in UI
6. **Dashboard:** summary endpoint + chart di frontend
7. **Polish:** validasi form, error handling, loading state