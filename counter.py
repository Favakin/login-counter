from collections import Counter

fails = Counter()

with open("auth.log") as log:
    for line in log:
        if "Failed password" in line:
            ip = line.split(" from ")[1].split()[0]
            fails[ip] += 1

for ip, count in fails.most_common():
    if count >= 3:
        print("ALERT:", ip, count)
