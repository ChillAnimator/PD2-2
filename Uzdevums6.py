# Label; MountPoint; TotalSize (MB); Used (%)
partitions = [
"System;/;50000;85",
"Data;/home;150000;40",
"Cache;/tmp;5000;10",
"Backup;/mnt/backup;500000;92",
"USB-Drive;/media/usb;16000;0",
"Logs;/var/log;10000;95",
"Database;/var/lib/mysql;80000;70",
"Shared;/mnt/shared;200000;15",
"Win-System;/mnt/win;100000;90",
"Recovery;/recovery;2000;98"
]

def calculate(partitions_list):
    result = []
    for part in partitions_list:
        parts = part.split(';')
        label = parts[0]
        total = int(parts[2])
        percent = int(parts[3])
        mb = int(total * (percent) / 100)
        result.append({"Label": label, "UsedMB": mb})
    return result
    
used_list = calculate(partitions)
for item in used_list:
    print(item)