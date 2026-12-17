
-- EduTrack Database Schema
-- Development Version: 0.1.0
-- Design Reference: DES-002 Version 0.2
-- Status: Development Draft

PRAGMA foreign_keys = ON;

-- =====================================
-- USERS TABLE
-- =====================================

CREATE TABLE IF NOT EXISTS users (
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    role TEXT NOT NULL
        CHECK (role IN ('student', 'lecturer'))
);

-- =====================================
-- PORTFOLIO ENTRIES TABLE
-- =====================================

CREATE TABLE IF NOT EXISTS portfolio_entries (
    entry_id INTEGER PRIMARY KEY AUTOINCREMENT,
    student_id INTEGER NOT NULL,
    title TEXT NOT NULL,
    description TEXT NOT NULL,
    created_at DATETIME NOT NULL
        DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (student_id)
        REFERENCES users(user_id)
);

-- =====================================
-- ASSESSMENTS TABLE
-- =====================================

CREATE TABLE IF NOT EXISTS assessments (
    assessment_id INTEGER PRIMARY KEY AUTOINCREMENT,
    entry_id INTEGER NOT NULL UNIQUE,
    lecturer_id INTEGER NOT NULL,
    marks INTEGER NOT NULL
        CHECK (
            typeof(marks) = 'integer'
            AND marks BETWEEN 0 AND 100
        ),
    feedback TEXT NOT NULL,
    assessed_at DATETIME NOT NULL
        DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (entry_id)
        REFERENCES portfolio_entries(entry_id),

    FOREIGN KEY (lecturer_id)
        REFERENCES users(user_id)
);


-- CR-003: Portfolio Query Optimization
CREATE INDEX IF NOT EXISTS idx_portfolio_student_created
ON portfolio_entries (
    student_id,
    created_at DESC,
    entry_id DESC
);
