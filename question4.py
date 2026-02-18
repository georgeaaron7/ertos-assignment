n = int(input("Enter number of processes: "))

processes = []

for i in range(n):
    at = int(input(f"Enter Arrival Time for P{i+1}: "))
    bt = int(input(f"Enter Burst Time for P{i+1}: "))
    pr = int(input(f"Enter Priority for P{i+1} (lower = higher priority): "))
    
    processes.append({
        "pid": i + 1,
        "at": at,
        "bt": bt,
        "rt": bt,      # remaining time
        "priority": pr,
        "ct": 0
    })

time = 0
completed = 0
preemptions = 0
last_process = None
gantt = []
idle_time = 0

while completed < n:
    
    # Get available processes
    available = [p for p in processes if p["at"] <= time and p["rt"] > 0]
    
    if not available:
        gantt.append("Idle")
        idle_time += 1
        time += 1
        continue
    
    # Select highest priority (lowest number)
    current = min(available, key=lambda x: x["priority"])
    
    # Check for preemption
    if last_process and last_process != current["pid"]:
        # If previous process still had remaining time, it's a preemption
        prev = next(p for p in processes if p["pid"] == last_process)
        if prev["rt"] > 0:
            preemptions += 1
    
    gantt.append(f"P{current['pid']}")
    
    current["rt"] -= 1
    time += 1
    last_process = current["pid"]
    
    if current["rt"] == 0:
        current["ct"] = time
        completed += 1

# ---- CPU Utilization ----
cpu_utilization = ((time - idle_time) / time) * 100

print("\nProcess\tAT\tBT\tPriority\tCT")

for p in processes:
    print(f"P{p['pid']}\t{p['at']}\t{p['bt']}\t{p['priority']}\t\t{p['ct']}")

print(f"\nTotal Preemptions: {preemptions}")
print(f"CPU Utilization: {cpu_utilization:.2f}%")

# ---- Timeline ----
print("\nScheduling Timeline:")
for t in range(len(gantt)):
    print(f"{t}-{t+1}: {gantt[t]}")
