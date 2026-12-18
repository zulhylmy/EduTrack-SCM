import sqlite3
import time
import statistics
import json
import hashlib
import sys
from pathlib import Path

phase = sys.argv[1]

db = sqlite3.connect(":memory:")

schema = Path("database/schema.sql").read_text(
    encoding="utf-8"
)

db.executescript(schema)

db.executemany(
    """
    INSERT INTO users
    (user_id, username, password_hash, role)
    VALUES (?, ?, ?, 'student')
    """,
    [
        (i, f"test_student_{i}", "test_only")
        for i in range(1, 101)
    ]
)

db.executemany(
    """
    INSERT INTO portfolio_entries
    (student_id, title, description, created_at)
    VALUES (?, ?, ?, ?)
    """,
    [
        (
            student,
            f"Portfolio {entry}",
            "Synthetic benchmark data",
            "2026-12-17 12:00:00"
        )
        for student in range(1, 101)
        for entry in range(1, 101)
    ]
)

db.commit()

query = """
SELECT entry_id, title, description, created_at
FROM portfolio_entries
WHERE student_id = ?
ORDER BY created_at DESC, entry_id DESC
"""

params = (50,)

plan = db.execute(
    "EXPLAIN QUERY PLAN " + query,
    params
).fetchall()

rows = db.execute(query, params).fetchall()

for _ in range(10):
    db.execute(query, params).fetchall()

samples = []

for _ in range(7):
    start = time.perf_counter()

    for _ in range(30):
        db.execute(query, params).fetchall()

    elapsed = (time.perf_counter() - start) * 1000
    samples.append(elapsed / 30)

median_ms = statistics.median(samples)

result = {
    "phase": phase,
    "sqlite_version": sqlite3.sqlite_version,
    "total_records": 10000,
    "returned_records": len(rows),
    "student_id": 50,
    "query_plan": [list(p) for p in plan],
    "median_query_ms": round(median_ms, 6),
    "samples_ms": [round(x, 6) for x in samples],
    "result_hash": hashlib.sha256(
        repr(rows).encode()
    ).hexdigest()
}

output = Path(sys.argv[2])

output.write_text(
    json.dumps(result, indent=2),
    encoding="utf-8"
)

print("=== CR-003 PERFORMANCE BENCHMARK ===")
print("Phase            :", phase)
print("Total records    :", result["total_records"])
print("Returned records :", len(rows))
print("Median query ms  :", result["median_query_ms"])
print("Query plan:")

for item in plan:
    print(item[3])

print("Result hash      :", result["result_hash"])
print("Report saved     :", output)

assert len(rows) == 100

print("BENCHMARK: PASS")

db.close()
