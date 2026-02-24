CREATE TABLE branches (
  id INTEGER PRIMARY KEY,
  name VARCHAR(120) UNIQUE NOT NULL,
  code VARCHAR(20) UNIQUE NOT NULL
);

CREATE TABLE users (
  id INTEGER PRIMARY KEY,
  email VARCHAR(255) UNIQUE NOT NULL,
  full_name VARCHAR(150) NOT NULL,
  hashed_password VARCHAR(255) NOT NULL,
  role VARCHAR(20) NOT NULL,
  branch_id INTEGER NOT NULL REFERENCES branches(id),
  is_active BOOLEAN NOT NULL DEFAULT TRUE
);

CREATE TABLE devices (
  id INTEGER PRIMARY KEY,
  device_id VARCHAR(100) UNIQUE NOT NULL,
  name VARCHAR(120) NOT NULL,
  location_hint VARCHAR(200) NOT NULL,
  api_key VARCHAR(255) UNIQUE NOT NULL,
  status VARCHAR(20) NOT NULL DEFAULT 'ACTIVE',
  branch_id INTEGER NOT NULL REFERENCES branches(id)
);

CREATE TABLE video_assets (
  id INTEGER PRIMARY KEY,
  title VARCHAR(150) NOT NULL,
  file_path VARCHAR(255) UNIQUE NOT NULL,
  mime_type VARCHAR(100) NOT NULL,
  duration_seconds INTEGER,
  uploaded_by INTEGER NOT NULL REFERENCES users(id),
  created_at TIMESTAMP NOT NULL
);

CREATE TABLE schedules (
  id INTEGER PRIMARY KEY,
  video_id INTEGER NOT NULL REFERENCES video_assets(id),
  device_id INTEGER NOT NULL REFERENCES devices(id),
  start_time TIMESTAMP NOT NULL,
  end_time TIMESTAMP NOT NULL,
  priority INTEGER NOT NULL DEFAULT 0,
  created_by INTEGER NOT NULL REFERENCES users(id),
  created_at TIMESTAMP NOT NULL,
  CONSTRAINT uq_device_timeslot UNIQUE (device_id, start_time, end_time)
);
