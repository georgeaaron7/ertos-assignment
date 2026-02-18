# FCFS Scheduling Algorithm

n = int(input("Enter number of processes: "))

processes = []

for i in range(n):
    at = int(input(f"Enter Arrival Time for P{i+1}: "))
    bt = int(input(f"Enter Burst Time for P{i+1}: "))
    processes.append([i+1, at, bt])

# Sort by Arrival Time
processes.sort(key=lambda x: x[1])

ct = []
tat = []
wt = []

current_time = 0

for p in processes:
    pid, at, bt = p
    
    # If CPU is idle
    if current_time < at:
        current_time = at
    
    completion_time = current_time + bt
    turnaround_time = completion_time - at
    waiting_time = turnaround_time - bt
    
    ct.append(completion_time)
    tat.append(turnaround_time)
    wt.append(waiting_time)
    
    current_time = completion_time

# Print Table
print("\nProcess\tAT\tBT\tCT\tTAT\tWT")

for i in range(n):
    print(f"P{processes[i][0]}\t{processes[i][1]}\t{processes[i][2]}\t{ct[i]}\t{tat[i]}\t{wt[i]}")

avg_wt = sum(wt) / n
avg_tat = sum(tat) / n

print(f"\nAverage Waiting Time: {avg_wt:.2f}")
print(f"Average Turnaround Time: {avg_tat:.2f}")

# Gantt Chart
print("\nGantt Chart:")
print(" | ", end="")

for p in processes:
    print(f"P{p[0]} | ", end="")

print("\n0", end="")

time = 0
for i in range(n):
    if time < processes[i][1]:
        time = processes[i][1]
    time += processes[i][2]
    print(f" {time}", end="")
