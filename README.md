# Digital Signage Management System (Supermarket)

Enterprise-ready solution with a **FastAPI backend** and **Flutter client** supporting:
- Admin console (authentication, device management visibility, schedule visibility)
- TV playback client mode (device-key authentication + periodic playback polling)
- Video storage in local media storage
- Conflict-safe scheduling per TV
- Clean layered architecture for future multi-branch scaling

## 1) Folder Structure

```text
.
├── backend/
│   ├── app/
│   │   ├── api/
│   │   │   ├── deps.py
│   │   │   └── v1/
│   │   │       ├── auth.py
│   │   │       ├── devices.py
│   │   │       ├── videos.py
│   │   │       ├── schedules.py
│   │   │       └── playback.py
│   │   ├── core/               # config, logging, security
│   │   ├── db/                 # SQLAlchemy base/session
│   │   ├── models/             # entities
│   │   ├── repositories/       # data-access layer
│   │   ├── services/           # business rules
│   │   ├── schemas/            # DTOs/validation
│   │   ├── storage/            # file storage adapter
│   │   └── main.py
│   ├── scripts/seed_data.py
│   ├── requirements.txt
│   └── .env.example
├── docs/
│   └── database_schema.sql
└── lib/
    ├── core/
    ├── features/
    │   ├── auth/
    │   ├── admin/
    │   └── tv/
    ├── models/
    └── services/
```

## 2) Database Schema

Tables:
- `branches` (future multi-branch support)
- `users` (role-based access)
- `devices` (TVs with unique device IDs + API keys)
- `video_assets` (uploaded files metadata)
- `schedules` (video assignment by TV/time/priority)

Full SQL DDL: `docs/database_schema.sql`

## 3) Core Models

- `User` with roles: `SUPER_ADMIN`, `ADMIN`, `OPERATOR`
- `Device` with unique `device_id` and per-device `api_key`
- `VideoAsset` for managed file storage
- `Schedule` with `priority`, start/end window, and conflict checks
- `Branch` for organizational scaling

## 4) API Routes (REST)

Base URL: `/api/v1`

### Auth
- `POST /auth/login`

Request:
```json
{ "email": "admin@supermarket.local", "password": "Admin@123" }
```

Response:
```json
{ "access_token": "<jwt>", "token_type": "bearer" }
```

### Devices (Admin)
- `POST /devices`
- `GET /devices`

### Videos (Admin)
- `POST /videos` (multipart form: `title`, `file`)
- `GET /videos`

### Schedules (Admin)
- `POST /schedules`
- `GET /schedules`

Create schedule request:
```json
{
  "video_id": 1,
  "device_ids": [1,2],
  "start_time": "2026-01-15T09:00:00Z",
  "end_time": "2026-01-15T11:00:00Z",
  "priority": 10
}
```

### TV Playback
- `GET /playback/active` with header `X-Device-Key: <device_api_key>`

Returns:
- active video payload, or
- fallback payload when no active schedule

## 5) Scheduling Logic

Rules implemented in service/repository layers:
1. `start_time < end_time`
2. For each TV: reject overlapping windows (`409 Conflict`)
3. Active playback query:
   - `start_time <= now <= end_time`
   - returns one item ordered by `priority DESC, created_at DESC`

## 6) TV Client Logic

Flutter `TvPlayerScreen`:
- Authenticates using device key
- Polls `/playback/active` every 20 seconds
- If response `mode=fallback`, shows default fallback state
- If response `mode=video`, shows active asset metadata (plug in native video player for full playback)

## 7) Setup Instructions

### Backend
1. `cd backend`
2. `python -m venv .venv && source .venv/bin/activate`
3. `pip install -r requirements.txt`
4. `cp .env.example .env`
5. `python -m backend.scripts.seed_data` *(or run equivalent import path from project root)*
6. `uvicorn app.main:app --reload --port 8000`

### Flutter Client
1. `flutter pub get`
2. Ensure API base URL in `lib/core/app_config.dart`
3. `flutter run`

## 8) Deployment Instructions

### Backend Production
- Run with Gunicorn + Uvicorn workers:
  - `gunicorn app.main:app -k uvicorn.workers.UvicornWorker -w 4 -b 0.0.0.0:8000`
- Place behind reverse proxy (Nginx/Traefik)
- Use managed PostgreSQL by setting `DATABASE_URL`
- Persist `MEDIA_ROOT` on durable volume/object storage adapter
- Rotate JWT secret and device keys via secrets manager

### Horizontal Scale Considerations
- Move media to S3-compatible storage and serve via CDN
- Add Redis for cache + distributed locks for scheduling jobs
- Use queue workers for transcoding/thumbnail jobs
- Add branch-level tenancy guards in repository filters

## 9) Seed Data

`backend/scripts/seed_data.py` creates:
- branch: `Main Supermarket`
- admin user: `admin@supermarket.local / Admin@123`
- TV device key: `tv_seed_key_001`

## 10) Security & Quality Notes

- JWT auth for admins
- Device key auth for TV clients
- Layered architecture (API → Service → Repository)
- Input validation through Pydantic schemas
- Structured logging bootstrap and explicit error handling

