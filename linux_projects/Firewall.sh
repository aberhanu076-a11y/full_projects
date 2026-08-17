#!/bin/bash

echo "========================================="
echo "   🛡️ FIREWALL CONFIG BACKUP & RESTORE  "
echo "========================================="

BACKUP_FILE="/mnt/c/Users/zewde/OneDrive/Desktop/full_projects/linux_projects/ufw_rules.backup"

echo "1) Save Firewall Rules (Backup)"
echo "2) Restore Firewall Rules (Restore)"
echo "3) Check Firewall Status"
echo "-----------------------------------------"
read -p "Enter your choice (1-3): " choice

case $choice in
    1)
        echo "backing up firewall rules..."
        sudo ufw show added > "$BACKUP_FILE"
        echo "SUCCESS: rules saved in $BACKUP_FILE"
        ;;
    2)
        echo "restoring firewall rules..."
        if [ ! -f "$BACKUP_FILE" ]; then
            echo "Error: backup file not found!"
            exit 1
        fi
        while read -r rule; do
            if [[ $rule == ufw* ]]; then
                sudo $rule
            fi
        done < "$BACKUP_FILE"
        echo "SUCCESS: Firewall rules restored perfectly!"
        ;;
    3)
        echo "[+] Current Firewall Status:"
        sudo ufw status verbose
        ;;
    *)
        echo "Invalid choice!"
        ;;
esac
echo "========================================="
