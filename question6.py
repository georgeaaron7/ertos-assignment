import math
from math import gcd

# ---------- Helper: LCM ----------
def lcm(a, b):
    return a * b // gcd(a, b)

def compute_hyperperiod(tasks):
    h = tasks[0]["T"]
    for t in tasks[1:]:
        h = lcm(h, t["T"])
    return h

# ---------- Input ----------
n = int(input("Enter number of periodic tasks: "))

tasks = []

for i in range(n):
    C = int(input(f"Enter Computation Time C{i+1}: "))
    T = int(input(f"Enter Period T{i+1}: "))
    tasks.append({
        "id": i + 1,
        "C": C,
        "T": T
    })

# ---------- Utilization ----------
U = sum(t["C"] / t["T"] for t in tasks)
print(f"\nTotal Processor Utilization = {U:.4f}")

if U <= 1:
    print("Schedulable under EDF (Necessary and sufficient condition).")
else:
    print("Not schedulable under EDF (Utilization > 1).")

# ---------- Simulation ----------
hyperperiod = compute_hyperperiod(tasks)
print(f"Hyperperiod = {hyperperiod}")

time = 0
gantt = []
missed_deadlines = []

# Initialize dynamic job parameters
for t in tasks:
    t["next_release"] = 0
    t["remaining"] = 0
    t["absolute_deadline"] = 0

while time < hyperperiod:
    
    # Release new jobs
    for t in tasks:
        if time == t["next_release"]:
            if t["remaining"] > 0:
                missed_deadlines.append((t["id"], time))
            t["remaining"] += t["C"]
            t["absolute_deadline"] = time + t["T"]
            t["next_release"] += t["T"]
    
    # Select job with earliest deadline
    ready = [t for t in tasks if t["remaining"] > 0]
    
    if ready:
        current = min(ready, key=lambda x: x["absolute_deadline"])
        gantt.append(f"T{current['id']}")
        current["remaining"] -= 1
    else:
        gantt.append("Idle")
    
    time += 1

# ---------- Output ----------
print("\nScheduling Timeline:")
for t in range(len(gantt)):
    print(f"{t}-{t+1}: {gantt[t]}")

if missed_deadlines:
    print("\nMissed Deadlines:")
    for task_id, t in missed_deadlines:
        print(f"Task {task_id} missed deadline at time {t}")
else:
    print("\nNo deadlines missed.")
