# OS Lab Task: Calculate Average Waiting Time & Turnaround Time
# (FCFS Scheduling, Considering Arrival Time + CPU Idle)

def find_avg_times(processes, n):
    # Sort processes by arrival time
    processes.sort(key=lambda x: x[1])  

    # Lists to store times
    waiting_time = [0] * n
    turnaround_time = [0] * n
    completion_time = [0] * n

    # First process always starts at its arrival
    completion_time[0] = processes[0][1] + processes[0][2]
    turnaround_time[0] = completion_time[0] - processes[0][1]
    waiting_time[0] = turnaround_time[0] - processes[0][2]

    # Remaining processes
    for i in range(1, n):
        # If CPU is idle before this process arrives
        if processes[i][1] > completion_time[i-1]:
            completion_time[i] = processes[i][1] + processes[i][2]
        else:
            completion_time[i] = completion_time[i-1] + processes[i][2]

        turnaround_time[i] = completion_time[i] - processes[i][1]
        waiting_time[i] = turnaround_time[i] - processes[i][2]

    # Calculate averages
    avg_wt = sum(waiting_time) / n
    avg_tat = sum(turnaround_time) / n

    # Print results
    print("PID\tArrival\tBurst\tWaiting\tTurnaround\tCompletion")
    for i in range(n):
        print(f"P{processes[i][0]}\t{processes[i][1]}\t{processes[i][2]}"
              f"\t{waiting_time[i]}\t{turnaround_time[i]}\t\t{completion_time[i]}")

    print(f"\nAverage Waiting Time: {avg_wt:.2f}")
    print(f"Average Turnaround Time: {avg_tat:.2f}")


# ---- Main Program ----
if __name__ == "__main__":
    # Example input: (PID, Arrival Time, Burst Time)
    processes = [
        (1, 0, 4),
        (2, 2, 3),
        (3, 6, 5),   # Notice arrival at 6 (CPU idle from 5 to 6)
        (4, 7, 4)
    ]
    
    find_avg_times(processes, len(processes))
