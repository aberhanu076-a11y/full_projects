import re
from collections import Counter

def parse_log(log_file):
    ip_pattern = re.compile(r'^(\d+\.\d+\.\d+\.\d+)')
    user_pattern = re.compile(r'-\s(\w+)\s')
    status_pattern = re.compile(r'"\s(\d{3})')
    
    ips = []
    users = []
    statuses = []
    
    with open(log_file, 'r') as f:
        for line in f:
            ip_match = ip_pattern.search(line)
            user_match = user_pattern.search(line)
            status_match = status_pattern.search(line)
            
            if ip_match:
                ips.append(ip_match.group(1))
            if user_match:
                users.append(user_match.group(1))
            if status_match:
                statuses.append(status_match.group(1))
    
    return ips, users, statuses

def generate_report(ips, users, statuses):
    print("\n" + "="*50)
    print("  SECURITY LOG REPORT")
    print("="*50)
    
    print(f"\n Total Entries: {len(ips)}")
    
    print("\nTop 5 IPs:")
    for ip, count in Counter(ips).most_common(5):
        print(f"    {ip}: {count} requests")
    
    print("\nTop 5 Users:")
    for user, count in Counter(users).most_common(5):
        print(f"    {user}: {count} requests")
    
    print("\n[+] Status Codes:")
    for status, count in sorted(Counter(statuses).items()):
        print(f"    {status}: {count}")
    
    print("\n" + "="*50)

def main():
    log_file = "access.log"
    try:
        ips, users, statuses = parse_log(log_file)
        generate_report(ips, users, statuses)
    except FileNotFoundError:
        print(f"Error: {log_file} not found!")

if __name__ == "__main__":
    main()