"""
Warehouse Fleet Monitor

Analyzes a fleet of warehouse robots (AMRs): status table, active robots,
battery and delivery stats, model counts, status checks, charge alerts
and a delivery leaderboard.

Practice: lists, dictionaries, tuples, sets, loops, list comprehensions.
Inspired by ENPM605 L03 topics; data and extra tasks are my own.
"""

fleet = [
    {
        "id": "AMR-01",
        "model": "Picker",
        "battery_pct": 82,
        "deliveries_today": 15,
        "status": "active",
    },
    {
        "id": "AMR-02",
        "model": "Forklift",
        "battery_pct": 18,
        "deliveries_today": 4,
        "status": "charging",
    },
    {
        "id": "AMR-03",
        "model": "Picker",
        "battery_pct": 64,
        "deliveries_today": 11,
        "status": "active",
    },
    {
        "id": "AMR-04",
        "model": "Tugger",
        "battery_pct": 39,
        "deliveries_today": 7,
        "status": "active",
    },
    {
        "id": "AMR-05",
        "model": "Forklift",
        "battery_pct": 91,
        "deliveries_today": 20,
        "status": "idle",
    },
    {
        "id": "AMR-06",
        "model": "Picker",
        "battery_pct": 55,
        "deliveries_today": 9,
        "status": "maintenance",
    },
]

print(f"{'id':<8}{'model':<10}{'battery':<9}{'status':<13}")
for robot in fleet:
    battery_text = f"{robot['battery_pct']}%"
    print(f"{robot['id']:<8}{robot['model']:<10}{battery_text:<9}{robot['status']:<13}")

active_list = [robot["id"] for robot in fleet if robot["status"] == "active"]

print(active_list)
