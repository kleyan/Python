fqdn = "mail01.corp.example.com"

components = fqdn.split(".")
hostname = components[0]
domain = '.'.join(components[1:])

print(hostname)
print(domain)

print(50*"=")
print(("SYSTEM REPORT").center(50))
print(50*"=")

raw = " ADMIN@Example.COM \n"
clean_email = raw.lower().strip()
print(clean_email)

print("backup"[::-1])
print("backup"[1:-1])
print("backup"[-3:])

used_gb = 187.55321
total_gb = 256
print(f"Disk: {used_gb:.2f}/{total_gb} GB ({used_gb/total_gb:.1%}% used)")

log_line = "2026-07-14 08:33:12 ERROR disk full on /dev/sda1"
log_split = log_line.split(" ")
date = log_split[0]
time = log_split[1]
log_level = " ".join(log_split[2::])
print(date)
print(time)
print(log_level)

s = "test"; s = s.upper(); print(s == "TEST")
