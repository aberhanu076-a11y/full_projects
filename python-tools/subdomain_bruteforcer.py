import requests
import argparse
import socket
from concurrent.futures import ThreadPoolExecutor

def check_subdomain(subdomain, domain):
    """Check if a subdomain is alive."""
    full_domain = f"{subdomain}.{domain}"
    
    try:
        ip = socket.gethostbyname(full_domain)
    except:
        return None
    
    for protocol in ['http', 'https']:
        url = f"{protocol}://{full_domain}"
        try:
            response = requests.get(url, timeout=2)
            if response.status_code < 400:
                return {
                    'subdomain': subdomain,
                    'full_domain': full_domain,
                    'ip': ip,
                    'status': response.status_code,
                    'url': url
                }
        except:
            pass
    
    return None

def brute_force(domain, wordlist, workers=50):
    """Brute force subdomains using threading."""
    print(f"\n Brute-forcing {domain} with {workers} threads...")
    
    try:
        with open(wordlist, 'r') as f:
            subdomains = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print(f"Error: {wordlist} not found!")
        return []
    
    print(f" Loaded {len(subdomains)} subdomains\n")
    
    found = []
    with ThreadPoolExecutor(max_workers=workers) as executor:
        futures = {executor.submit(check_subdomain, sub, domain): sub for sub in subdomains}
        for future in futures:
            result = future.result()
            if result:
                found.append(result)
                print(f"{result['full_domain']} -> {result['ip']} ({result['url']})")
    
    print(f"\n Found {len(found)} subdomains")
    return found

def main():
    parser = argparse.ArgumentParser(description="Subdomain Brute-Forcer")
    parser.add_argument("-d", "--domain", required=True, help="Target domain")
    parser.add_argument("-w", "--wordlist", default="subdomains.txt", help="Wordlist file")
    parser.add_argument("-t", "--threads", type=int, default=50, help="Number of threads")
    args = parser.parse_args()
    
    brute_force(args.domain, args.wordlist, args.threads)

if __name__ == "__main__":
    main()
