from collections import deque

n = int(input("Enter number of processes: "))
time_quantum = int(input("Enter Time Quantum: "))

processes = []

for i in range(n):
    at = int(input(f"Enter Arrival Time for P{i+1}: "))
    bt = int(input(f"Enter Burst Time for P{i+1}: "))
    processes.append({
        "pid": i + 1,
        "at": at,
        "bt": bt,
        "rt": bt,          # remaining time
        "start": -1,       # first response time tracker
        "ct": 0
    })

# Sort by arrival time
processes.sort(key=lambda x: x["at"])

time = 0
queue = deque()
i = 0   # pointer for arrivals
completed = 0
gantt = []

while completed < n:
    
    # Add newly arrived processes to queue
    while i < n and processes[i]["at"] <= time:
        queue.append(processes[i])
        i += 1
    
    if not queue:
        gantt.append("Idle")
        time += 1
        continue
    
    current = queue.popleft()
    
    # Record first response time
    if current["start"] == -1:
        current["start"] = time
    
    execution_time = min(time_quantum, current["rt"])
    
    # Execute process
    for _ in range(execution_time):
        gantt.append(f"P{current['pid']}")
        time += 1
        
        # Check new arrivals during execution
        while i < n and processes[i]["at"] <= time:
            queue.append(processes[i])
            i += 1
    
    current["rt"] -= execution_time
    
    if current["rt"] > 0:
        queue.append(current)
    else:
        current["ct"] = time
        completed += 1

# ---- Calculate Response Times ----
total_response = 0

print("\nProcess\tAT\tBT\tResponse Time")

for p in processes:
    response_time = p["start"] - p["at"]
    total_response += response_time
    print(f"P{p['pid']}\t{p['at']}\t{p['bt']}\t{response_time}")

print(f"\nAverage Response Time: {total_response/n:.2f}")

# ---- Scheduling Timeline ----
print("\nScheduling Timeline:")
for t in range(len(gantt)):
    print(f"{t}-{t+1}: {gantt[t]}")