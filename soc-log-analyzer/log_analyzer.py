import re

log_file = open("sample_log.txt")

ip_pattern = r"\d+\.\d+\.\d+\.\d+"

ip_counts = {}

for line in log_file:

    ip = re.findall(ip_pattern, line)

    if ip:
        ip = ip[0]

        if ip not in ip_counts:
            ip_counts[ip] = 1
        else:
            ip_counts[ip] += 1


print("\nLogin Attempts by IP:\n")

for ip, count in ip_counts.items():
    print(ip, ":", count)

print("\nSuspicious IPs (more than 3 attempts):\n")

for ip, count in ip_counts.items():
    if count > 3:
        print("ALERT:", ip, "has", count, "failed attempts")