#  Linux Foundation Projects 

**Author:** Amanuel  
**Date:** August 2026  


##  Overview

This report summarizes 6 Bash projects built to automate system administration and security tasks. Each script solves a real-world operational problem.


##  Projects

### 1. System Monitor
**File:** `system_monitor.sh`  
**What it dos:** Displays CPU, RAM, and disk usage in real-time.  
**Key commands:** `ps`, `free -h`, `df -h`, `bc`  
**Why it matters:** Quick health check for any Linux server.


### 2. Automated Backup (rsync)
**File:** `automated_backup.sh`  
**What it does:** Syncs files to a backup directory using `rsync`.  
**Key commnds:** `rsync -av --delete`, `mkdir -p`  
**Why it matters:** Prevents data loss with incremental backups.


### 3. Disk Usage Alert
**File:** `disk_alert.sh`  
**What it does:** Checks disk usage and alerts if it exceeds 80%.  
**Key commands:** `df -h`, `awk`, `tr`  
**Why it matters:** Early warning system to avoid full disks.


### 4. Firewall Backup & Restore
**File:** `firewall_backup.sh`  
**What it does:** Saves and restores UFW firewall rules.  
**Key commands:** `ufw show added`, `ufw status verbose`  
**Why it matters:** Quick disaster recovery for firewall cnfigs.


### 5. Log Parser (Failed Logins)
**File:** `log_parser.sh`  
**What it does:** Extracts failed login attempts from auth logs.  
**Key commands:** `grep -i`, `wc -l`  
**Why it matters:** Identifies brute-force attacks and supicious IPs.


### 6. Auto-Recon Tool
**File:** `auto_recon.sh`  
**What it does:** Scans a target for open ports and generates a report.  
**Key commands:** `read`, `tee`, `date`, `nmap` (optional)  
**Why it matters:** Quick external reconnaissance for penetation testing.
