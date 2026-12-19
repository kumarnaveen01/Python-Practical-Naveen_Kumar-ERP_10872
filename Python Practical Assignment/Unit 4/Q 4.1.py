#Name : NAVEEN KUMAR, ERP ID: RU-25-10872, UNIT 4, Q.No. 4.1

from collections import Counter
from datetime import datetime

# Create server.log file
logs = [
    "2026-12-19 10:00:01 INFO Server started",
    "2026-12-19 10:01:02 INFO User login successful",
    "2026-12-19 10:02:03 WARNING High memory usage",
    "2026-12-19 10:03:04 ERROR Database connection failed",
    "2026-12-19 10:04:05 INFO Request processed",
    "2026-12-19 10:05:06 INFO User logout successful",
    "2026-12-19 10:06:07 WARNING Disk space is low",
    "2026-12-19 10:07:08 ERROR File not found",
    "2026-12-19 10:08:09 INFO Server running",
    "2026-12-19 10:09:10 INFO New user registered",
    "2026-12-19 10:10:11 WARNING CPU usage is high",
    "2026-12-19 10:11:12 ERROR Network failed",
    "2026-12-19 10:12:13 INFO Backup completed",
    "2026-12-19 10:13:14 INFO Request successful",
    "2026-12-19 10:14:15 WARNING Slow response",
    "2026-12-19 10:15:16 ERROR Server timeout",
    "2026-12-19 10:16:17 INFO User login",
    "2026-12-19 10:17:18 INFO Server started",
    "2026-12-19 10:18:19 WARNING Memory usage high",
    "2026-12-19 10:19:20 ERROR Database error"
]

with open("server.log", "w") as f:
    f.write("\n".join(logs))

# Read log file
with open("server.log", "r") as f:
    data = f.read()

lines = data.splitlines()
words = data.lower().split()

# Count details
total_lines = len(lines)
total_words = len(words)
total_chars = len(data)

info = sum(" INFO " in line for line in lines)
warning = sum(" WARNING " in line for line in lines)
error = sum(" ERROR " in line for line in lines)

# Top 5 frequent words
clean_words = []

for word in words:
    word = word.strip(".,:!?")
    clean_words.append(word)

top_words = Counter(clean_words).most_common(5)

# Write report
with open("report.txt", "w") as f:
    f.write("===== SERVER LOG REPORT =====\n")
    f.write("Total Lines: " + str(total_lines) + "\n")
    f.write("Total Words: " + str(total_words) + "\n")
    f.write("Total Characters: " + str(total_chars) + "\n")
    f.write("INFO: " + str(info) + "\n")
    f.write("WARNING: " + str(warning) + "\n")
    f.write("ERROR: " + str(error) + "\n")

    f.write("\nTop 5 Frequent Words:\n")
    for word, count in top_words:
        f.write(word + " : " + str(count) + "\n")

# Append execution time
with open("audit.txt", "a") as f:
    f.write("Executed at: " + str(datetime.now()) + "\n")

print("Server log created successfully!")
print("Total Lines:", total_lines)
print("Total Words:", total_words)
print("Total Characters:", total_chars)
print("INFO:", info)
print("WARNING:", warning)
print("ERROR:", error)
print("Top 5 Words:", top_words)
print("Report and Audit files generated!")

