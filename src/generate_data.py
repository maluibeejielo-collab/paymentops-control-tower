
import csv
import random
from datetime import datetime, timedelta, timezone
from pathlib import Path

# Create a folder for our generated data.
data_folder = Path(__file__).resolve().parent.parent / "data"
data_folder.mkdir(exist_ok=True)

# Use a fixed seed so we can reproduce the same data.
rng = random.Random(42)

payments = []
settlements = []

statuses = ["SETTLED"] * 160 + ["FAILED"] * 20 + ["PENDING"] * 20
rng.shuffle(statuses)

start_date = datetime(2026, 12, 1, 9, 0, tzinfo=timezone.utc)

# Generate 200 payment transactions.
for i, status in enumerate(statuses, start=1):
    payment_id = f"PAY-{i:05d}"
    amount = f"{rng.randint(2500, 250000) / 100:.2f}"
    created_at = start_date + timedelta(minutes=30 * i)

    payments.append({
        "payment_id": payment_id,
        "created_at": created_at.isoformat(),
        "rail": rng.choice(["ACH", "WIRE", "RTP"]),
        "amount_usd": amount,
        "status": status
    })

    # Successful payments should have settlement records.
    if status == "SETTLED":
        settlements.append({
            "settlement_id": f"STL-{i:05d}",
            "payment_id": payment_id,
            "settled_at": (
                created_at + timedelta(hours=2)
            ).isoformat(),
            "amount_usd": amount
        })

# Introduce three intentional reconciliation problems.
settlements.pop(0)                      # Missing settlement
settlements[0]["amount_usd"] = "0.01"   # Amount mismatch

settlements.append({
    "settlement_id": "STL-ORPHAN",
    "payment_id": "PAY-99999",
    "settled_at": start_date.isoformat(),
    "amount_usd": "500.00"
})

# Save the data as CSV files.
for filename, records in [
    ("payments.csv", payments),
    ("settlements.csv", settlements)
]:
    filepath = data_folder / filename

    with open(filepath, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=records[0].keys())
        writer.writeheader()
        writer.writerows(records)

    print(f"Created {filename}: {len(records)} records")
