
import argparse, json, time, requests, platform, datetime as dt, random

def main():
    p = argparse.ArgumentParser()
    p.add_argument('--url', default='http://127.0.0.1:8000', help='Base URL')
    p.add_argument('--api-key', default=None, help='X-API-KEY (optional)')
    p.add_argument('--sleep', type=float, default=0.5)
    args = p.parse_args()

    headers = {'Content-Type': 'application/json'}
    if args.api_key:
        headers['X-API-KEY'] = args.api_key

    payload = {
        "device": platform.node(),
        "value": random.randint(0, 100),
        "timestamp": dt.datetime.utcnow().isoformat(),
        "note": "sobrescribe todo el archivo con este JSON"
    }
    r = requests.post(f"{args.url}/api/save", headers=headers, data=json.dumps(payload))
    print("POST /api/save:", r.status_code, r.text)
    time.sleep(args.sleep)

    r = requests.get(f"{args.url}/api/data", headers=headers)
    print("GET /api/data:", r.status_code, r.text)

if __name__ == "__main__":
    main()
