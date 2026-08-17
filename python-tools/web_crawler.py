import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import argparse

def crawl(url, depth=1, visited=None):
    """Crawl a URL and extract all links."""
    if visited is None:
        visited = set()
    
    if url in visited or depth < 0:
        return visited
    
    visited.add(url)
    print(f" Crawling: {url} (Depth: {depth})")
    
    try:
        response = requests.get(url, timeout=3)
        soup = BeautifulSoup(response.text, 'html.parser')
        
        for a in soup.find_all('a', href=True):
            href = urljoin(url, a['href'])
            if urlparse(href).netloc == urlparse(url).netloc:
                if href not in visited:
                    crawl(href, depth-1, visited)
        
        for form in soup.find_all('form'):
            action = form.get('action')
            if action:
                action_url = urljoin(url, action)
                print(f"    [FORM] {form.get('method', 'GET')} {action_url}")
        
        for script in soup.find_all('script', src=True):
            print(f"    [JS] {urljoin(url, script['src'])}")
    
    except Exception as e:
        print(f"    Error: {e}")
    
    return visited

def main():
    parser = argparse.ArgumentParser(description="Web Crawler")
    parser.add_argument("-u", "--url", required=True, help="Starting URL")
    parser.add_argument("-d", "--depth", type=int, default=2, help="Crawl depth")
    args = parser.parse_args()
    
    print(f"\nStarting crawl on {args.url}")
    print(f" Max depth: {args.depth}\n")
    
    visited = crawl(args.url, args.depth)
    
    print(f"\n Crawled {len(visited)} unique URLs")
    for url in sorted(visited):
        print(f"    - {url}")

if __name__ == "__main__":
    main()