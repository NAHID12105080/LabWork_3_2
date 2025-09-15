# OS Lab Task: Calculate Average Waiting Time & Turnaround Time
# (FCFS Scheduling, No arrival time considered)

def find_waiting_time(burst_times):
    n = len(burst_times)
    waiting_time = [0] * n
    
    # Waiting time for first process is always 0
    for i in range(1, n):
        waiting_time[i] = waiting_time[i-1] + burst_times[i-1]
    
    return waiting_time

def find_turnaround_time(burst_times, waiting_time):
    n = len(burst_times)
    turnaround_time = [0] * n
    
    for i in range(n):
        turnaround_time[i] = burst_times[i] + waiting_time[i]
    
    return turnaround_time

def find_avg_times(burst_times):
    n = len(burst_times)
    
    # Calculate waiting time & turnaround time
    waiting_time = find_waiting_time(burst_times)
    turnaround_time = find_turnaround_time(burst_times, waiting_time)
    
    # Calculate averages
    total_wt = sum(waiting_time)
    total_tat = sum(turnaround_time)
    avg_wt = total_wt / n
    avg_tat = total_tat / n
    
    # Print results
    print("Process\tBurst Time\tWaiting Time\tTurnaround Time")
    for i in range(n):
        print(f"P{i+1}\t{burst_times[i]}\t\t{waiting_time[i]}\t\t{turnaround_time[i]}")
    
    print(f"\nAverage Waiting Time: {avg_wt:.2f}")
    print(f"Average Turnaround Time: {avg_tat:.2f}")

# ---- Main Program ----
if __name__ == "__main__":
    # Example input
    burst_times = [5, 8, 12]   # You can change burst times for testing
    
    find_avg_times(burst_times)
