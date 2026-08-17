#!/bin/bash

echo "************************************"
echo "    AUTOMATED BACKUP SYSTEM (rsync) "
echo "************************************"

SOURCE_DIR="/mnt/c/Users/zewde/OneDrive/Desktop/full_projects/linux_projects"
BACKUP_DIR="/mnt/c/Users/zewde/OneDrive/Desktop/full_projects/backup_destination"


if [ ! -d "$BACKUP_DIR" ]; then
    echo "[+] creating backup directory..."
    mkdir -p "$BACKUP_DIR"
fi

echo "[+] startng backup from $SOURCE_DIR to $BACKUP_DIR..."

rsync -av --delete "$SOURCE_DIR/" "$BACKUP_DIR/"

if [ $? -eq 0 ]; then
    echo "===================================="
    echo "SUCCESS: Backup completed perfectly!"
    echo "Time: $(date)"
    echo "===================================="
else
    echo "ERROR: Backup failed!"
    exit 1
fi
