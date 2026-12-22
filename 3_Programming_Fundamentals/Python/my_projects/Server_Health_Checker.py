# Server Health Checker - write a program to determine a servers health from input data
hostname = input("\nWhat is the servers hostname? ")
cpu_used_percent = float(input("What percentage of the CPU is being used? "))
memory_used_percent = float(input("What percentage of the memory is being used? "))
disk_used_percent = float(input("What percentage of the disk is being used? "))
server_healthy = True

print("\nServer Metrics")
print(f"Server Hostname: {hostname}")
print(f"CPU Used: {cpu_used_percent:.2f}%")
print(f"Memory Used: {memory_used_percent:.2f}%")
print(f"Disk Used: {disk_used_percent:.2f}%")

print("\nServer Health Report")
print("--------------------")
print(f"\nServer Hostname: {hostname}\n")

if cpu_used_percent >= 80:
    server_healthy = False
    print(f"WARNING: CPU utilisation is {cpu_used_percent:.2f}% - the threshold is 80%.")

if cpu_used_percent < 80:
    print("CPU utilisation is normal.")

if memory_used_percent >= 85:
    server_healthy = False
    print(f"WARNING: Memory utilisation is {memory_used_percent:.2f}% - the threshold is 85%.")

if memory_used_percent < 85:
    print("Memory utilisation is normal.")

if disk_used_percent >= 90:
    server_healthy = False
    print(f"WARNING: Disk utilisation is {disk_used_percent:.2f}% - the threshold is 90%.")

if disk_used_percent < 90:
    print("Disk utilisation is normal.")

print(f"Server Healthy: {server_healthy}")
print("\n")