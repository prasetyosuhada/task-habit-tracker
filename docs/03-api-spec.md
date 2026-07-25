# API Specification: Task & Habit Tracker

**Versi:** 0.1
**Tanggal:** 25 Juli 2026
**Status:** Draft

---

## 1. Tujuan Dokumen

Dokumen ini mendefinisikan kontrak API untuk aplikasi Task & Habit Tracker MVP. Tujuannya adalah memastikan frontend dan backend dapat berkomunikasi dengan format yang konsisten, sehingga pengembangan dan integrasi berjalan lebih mudah.

---

## 2. Basis URL

Semua endpoint API berada di bawah prefix berikut:

```text
/api
```

Contoh:

```text
GET /api/tasks
```

---

## 3. Format Umum Response

### 3.1 Response Sukses

Format respons yang disarankan:

```json
{
  "data": {},
  "message": "Success"
}
```

Untuk list data:

```json
{
  "data": [],
  "message": "Success"
}
```

### 3.2 Response Error

```json
{
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Title is required"
  }
}
```

---

## 4. Task API

### 4.1 Endpoint: List Tasks

**Method:** GET  
**Path:** `/api/tasks`

#### Query Parameters

- `status` (optional): `todo | in_progress | done`
- `category` (optional): string
- `priority` (optional): `low | medium | high`
- `sort` (optional): `deadline | priority`
- `order` (optional): `asc | desc`

#### Response Example

```json
{
  "data": [
    {
      "id": 1,
      "title": "Review proposal",
      "description": "Check the latest draft",
      "category": "Work",
      "priority": "high",
      "status": "todo",
      "deadline": "2026-07-26T10:00:00Z",
      "created_at": "2026-07-25T08:30:00Z",
      "updated_at": "2026-07-25T08:30:00Z"
    }
  ],
  "message": "Success"
}
```

---

### 4.2 Endpoint: Create Task

**Method:** POST  
**Path:** `/api/tasks`

#### Request Body

```json
{
  "title": "Review proposal",
  "description": "Check the latest draft",
  "category": "Work",
  "priority": "high",
  "status": "todo",
  "deadline": "2026-07-26T10:00:00Z"
}
```

#### Validation Rules

- `title` wajib diisi
- `priority` harus salah satu nilai: `low`, `medium`, `high`
- `status` harus salah satu nilai: `todo`, `in_progress`, `done`
- `deadline` boleh nullable

#### Response Example

```json
{
  "data": {
    "id": 1,
    "title": "Review proposal",
    "description": "Check the latest draft",
    "category": "Work",
    "priority": "high",
    "status": "todo",
    "deadline": "2026-07-26T10:00:00Z",
    "created_at": "2026-07-25T08:30:00Z",
    "updated_at": "2026-07-25T08:30:00Z"
  },
  "message": "Task created successfully"
}
```

---

### 4.3 Endpoint: Get Task Detail

**Method:** GET  
**Path:** `/api/tasks/{id}`

#### Response Example

```json
{
  "data": {
    "id": 1,
    "title": "Review proposal",
    "description": "Check the latest draft",
    "category": "Work",
    "priority": "high",
    "status": "todo",
    "deadline": "2026-07-26T10:00:00Z",
    "created_at": "2026-07-25T08:30:00Z",
    "updated_at": "2026-07-25T08:30:00Z"
  },
  "message": "Success"
}
```

---

### 4.4 Endpoint: Update Task

**Method:** PUT  
**Path:** `/api/tasks/{id}`

#### Request Body

```json
{
  "title": "Updated title",
  "description": "Updated description",
  "category": "Personal",
  "priority": "medium",
  "status": "in_progress",
  "deadline": "2026-07-27T09:00:00Z"
}
```

#### Response Example

```json
{
  "data": {
    "id": 1,
    "title": "Updated title",
    "description": "Updated description",
    "category": "Personal",
    "priority": "medium",
    "status": "in_progress",
    "deadline": "2026-07-27T09:00:00Z",
    "created_at": "2026-07-25T08:30:00Z",
    "updated_at": "2026-07-25T09:10:00Z"
  },
  "message": "Task updated successfully"
}
```

---

### 4.5 Endpoint: Delete Task

**Method:** DELETE  
**Path:** `/api/tasks/{id}`

#### Response Example

```json
{
  "message": "Task deleted successfully"
}
```

---

### 4.6 Endpoint: Quick Update Task Status

**Method:** PATCH  
**Path:** `/api/tasks/{id}/status`

#### Request Body

```json
{
  "status": "done"
}
```

#### Response Example

```json
{
  "data": {
    "id": 1,
    "status": "done"
  },
  "message": "Task status updated successfully"
}
```

---

## 5. Habit API

### 5.1 Endpoint: List Habits

**Method:** GET  
**Path:** `/api/habits`

#### Response Example

```json
{
  "data": [
    {
      "id": 1,
      "name": "Read 20 minutes",
      "description": "Daily reading habit",
      "frequency_type": "daily",
      "custom_days": null,
      "color": "#4F46E5",
      "created_at": "2026-07-25T08:30:00Z",
      "updated_at": "2026-07-25T08:30:00Z"
    }
  ],
  "message": "Success"
}
```

---

### 5.2 Endpoint: Create Habit

**Method:** POST  
**Path:** `/api/habits`

#### Request Body

```json
{
  "name": "Read 20 minutes",
  "description": "Daily reading habit",
  "frequency_type": "daily",
  "custom_days": null,
  "color": "#4F46E5"
}
```

#### Validation Rules

- `name` wajib diisi
- `frequency_type` harus salah satu: `daily`, `weekly`, `custom`
- `custom_days` wajib diisi jika `frequency_type` adalah `custom`

#### Response Example

```json
{
  "data": {
    "id": 1,
    "name": "Read 20 minutes",
    "description": "Daily reading habit",
    "frequency_type": "daily",
    "custom_days": null,
    "color": "#4F46E5",
    "created_at": "2026-07-25T08:30:00Z",
    "updated_at": "2026-07-25T08:30:00Z"
  },
  "message": "Habit created successfully"
}
```

---

### 5.3 Endpoint: Get Habit Detail

**Method:** GET  
**Path:** `/api/habits/{id}`

#### Response Example

```json
{
  "data": {
    "id": 1,
    "name": "Read 20 minutes",
    "description": "Daily reading habit",
    "frequency_type": "daily",
    "custom_days": null,
    "color": "#4F46E5",
    "streak": 5,
    "longest_streak": 8,
    "logs": [
      {
        "date": "2026-07-25",
        "completed": true
      }
    ],
    "created_at": "2026-07-25T08:30:00Z",
    "updated_at": "2026-07-25T08:30:00Z"
  },
  "message": "Success"
}
```

---

### 5.4 Endpoint: Update Habit

**Method:** PUT  
**Path:** `/api/habits/{id}`

#### Request Body

```json
{
  "name": "Read 30 minutes",
  "description": "Updated reading habit",
  "frequency_type": "daily",
  "custom_days": null,
  "color": "#10B981"
}
```

#### Response Example

```json
{
  "data": {
    "id": 1,
    "name": "Read 30 minutes",
    "description": "Updated reading habit",
    "frequency_type": "daily",
    "custom_days": null,
    "color": "#10B981",
    "created_at": "2026-07-25T08:30:00Z",
    "updated_at": "2026-07-25T09:00:00Z"
  },
  "message": "Habit updated successfully"
}
```

---

### 5.5 Endpoint: Delete Habit

**Method:** DELETE  
**Path:** `/api/habits/{id}`

#### Response Example

```json
{
  "message": "Habit deleted successfully"
}
```

---

## 6. Habit Log API

### 6.1 Endpoint: Check-in Habit

**Method:** POST  
**Path:** `/api/habits/{id}/checkin`

#### Request Body

```json
{
  "date": "2026-07-25",
  "completed": true
}
```

#### Validation Rules

- `date` wajib diisi dalam format `YYYY-MM-DD`
- `completed` wajib berupa boolean

#### Response Example

```json
{
  "data": {
    "habit_id": 1,
    "date": "2026-07-25",
    "completed": true
  },
  "message": "Habit checked in successfully"
}
```

---

### 6.2 Endpoint: Get Habit Logs

**Method:** GET  
**Path:** `/api/habits/{id}/logs`

#### Query Parameters

- `start_date` (optional): format `YYYY-MM-DD`
- `end_date` (optional): format `YYYY-MM-DD`

#### Response Example

```json
{
  "data": [
    {
      "date": "2026-07-20",
      "completed": true
    },
    {
      "date": "2026-07-21",
      "completed": false
    }
  ],
  "message": "Success"
}
```

---

## 7. Dashboard API

### 7.1 Endpoint: Dashboard Summary

**Method:** GET  
**Path:** `/api/dashboard/summary`

#### Response Example

```json
{
  "data": {
    "due_today": 2,
    "due_this_week": 5,
    "habits_pending_today": 3,
    "weekly_progress": [
      {
        "date": "2026-07-19",
        "completed_tasks": 2,
        "completed_habits": 1
      },
      {
        "date": "2026-07-20",
        "completed_tasks": 1,
        "completed_habits": 2
      }
    ]
  },
  "message": "Success"
}
```

---

## 8. Status Codes

API diharapkan menggunakan status code HTTP standar berikut:

- `200 OK` untuk request berhasil
- `201 Created` untuk resource yang baru dibuat
- `204 No Content` untuk delete berhasil jika diperlukan
- `400 Bad Request` untuk input tidak valid
- `404 Not Found` untuk resource tidak ditemukan
- `422 Unprocessable Entity` untuk validasi domain yang lebih spesifik
- `500 Internal Server Error` untuk error server

---

## 9. Catatan Implementasi

- Semua tanggal disarankan menggunakan format ISO 8601 untuk datetime, misalnya `2026-07-25T08:30:00Z`.
- Semua tanggal untuk log habit disarankan menggunakan format `YYYY-MM-DD`.
- Jika suatu resource tidak ditemukan, API sebaiknya mengembalikan pesan error yang jelas dan konsisten.
- Frontend dapat mengandalkan struktur response yang seragam untuk memudahkan handling UI.

---

## 10. Kesimpulan

Dokumen ini memberikan kontrak API yang cukup jelas untuk implementasi MVP. Dengan struktur yang konsisten, frontend dan backend dapat dikembangkan secara paralel dan diintegrasikan dengan lebih mudah.
