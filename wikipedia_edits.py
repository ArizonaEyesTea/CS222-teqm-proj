import sys
import requests

def fetch_revisions(article, limit=30):
    url = "https://en.wikipedia.org/w/api.php"
    
    p = {
        "action": "query",
        "format": "json",
        "prop": "revisions",
        "titles": article,
        "rvprop": "timestamp|user",
        "rvlimit": str(limit),
        "redirects": "" 
    }
    
    h = {
        "User-Agent": "MyCustomWikiScript/1.0"
    }

    try:
        resp = requests.get(url, params=p, headers=h, timeout=10)
        resp.raise_for_status() 
        data = resp.json()
    except requests.RequestException as e:
        print("Uh oh, network or request error:", e)
        sys.exit(3)
    except ValueError:
        print("Couldn't parse the JSON response.")
        sys.exit(3)

    q = data.get("query", {})
    
    if q.get("redirects"):
        redir_to = q["redirects"][0].get("to")
        print(f"Heads up, redirected to {redir_to}")

    pages = q.get("pages", {})
    page = list(pages.values())[0] if pages else None 

    if not page or "missing" in page:
        print(f"Couldn't find an article for '{article}'. Bummer.")
        sys.exit(2)

    revs = page.get("revisions", [])
    
    for r in revs:
        print(f"{r['timestamp']} by {r['user']}")

    sys.exit(0)

def main():
    if len(sys.argv) < 2:
        print("Need an article name, please!")
        sys.exit(1)
        
    article_title = " ".join(sys.argv[1:]).strip()
    fetch_revisions(article_title)

if __name__ == "__main__":
    main()