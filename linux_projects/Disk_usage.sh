#!/bin/bash

echo "========================================="
echo "       DISK USAGE ALERT SYSTEM           "
echo "========================================="

current_usage=$(df -h | awk 'NR==4 {print $5}' | tr -d '%')

THRESHOLD=80

echo "[+] checking current disk status..."
echo "-> curent Disk Usage: $current_usage%"
echo "-> danger Threshold: $THRESHOLD%"
echo "-----------------------------------------"

if [ "$current_usage" -gt "$THRESHOLD" ]; then
    echo "WARNING!!! Danger Zone! Your disk usage is at $current_usage%!"
    echo "Plase clean up your files immediately to prevent system crash."
else
    echo "SAFE: Your disk space is healthy ($current_usage%). Keep building!"
fi

echo "========================================="
