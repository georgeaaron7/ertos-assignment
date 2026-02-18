# Shortest Remaining Time First (SRTF)

n = int(input("Enter number of processes: "))

processes = []

for i in range(n):
    at = int(input(f"Enter Arrival Time for P{i+1}: "))
    bt = int(input(f"Enter Burst Time for P{i+1}: "))
    processes.append({
        "pid": i + 1,
        "at": at,
        "bt": bt,
        "rt": bt,      # remaining time
        "ct": 0
    })

time = 0
completed = 0
gantt = []

while completed < n:
    
    # Find process with minimum remaining time at current time
    available = [p for p in processes if p["at"] <= time and p["rt"] > 0]
    
    if not available:
        gantt.append("Idle")
        time += 1
        continue
    
    current = min(available, key=lambda x: x["rt"])
    
    gantt.append(f"P{current['pid']}")
    
    current["rt"] -= 1
    time += 1
    
    if current["rt"] == 0:
        current["ct"] = time
        completed += 1

# Calculate TAT and WT
total_tat = 0
total_wt = 0

print("\nProcess\tAT\tBT\tCT\tTAT\tWT")

for p in processes:
    tat = p["ct"] - p["at"]
    wt = tat - p["bt"]
    total_tat += tat
    total_wt += wt
    
    print(f"P{p['pid']}\t{p['at']}\t{p['bt']}\t{p['ct']}\t{tat}\t{wt}")

print(f"\nAverage Turnaround Time: {total_tat/n:.2f}")
print(f"Average Waiting Time: {total_wt/n:.2f}")

# Scheduling Timeline
print("\nScheduling Timeline:")
for t in range(len(gantt)):
    print(f"{t}-{t+1}: {gantt[t]}")
