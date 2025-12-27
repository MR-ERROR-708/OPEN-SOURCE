#Decode By Error x Ethan

import requests, os, re, sys, json, time, threading, random
from datetime import datetime

ses = requests.Session()
log_file = "spamshare_log.txt"
cookie_file = "cookies.txt"

success_count = 0
fail_count = 0

def check_approval():
    try:
        uid = str(os.geteuid()) + os.getlogin()
    except:
        uid = str(os.getpid()) + os.name
    local_key = "ISMAEL-" + uid
    print(f"[KEY] Your Approval Key: {local_key}")
    try:
        url = "https://github.com/KCL-404/IT/blob/main/key.txt"
        keys = requests.get(url).text
        if local_key in keys:
            return True
        else:
            input("[!] Key not approved. Press Enter to exit.")
            sys.exit("[x] Request approval and try again.")
    except:
        print("[x] Failed to validate key. Check your connection.")
        sys.exit()

def log_result(message):
    with open(log_file, "a") as f:
        f.write(f"{datetime.now()} - {message}\n")

def save_cookie(cookie):
    with open(cookie_file, "a") as f:
        f.write(cookie.strip() + "\n")

def get_token(cookie):
    try:
        headers = {
            "user-agent": "Mozilla/5.0 (Linux; Android 8.1.0)",
            "accept-language": "en-US"
        }
        res = ses.get("https://business.facebook.com/business_locations", headers=headers, cookies={"cookie": cookie})
        token = re.search(r"(EAAG\w+)", res.text).group(1)
        return token
    except:
        return None

def manage_cookies():
    os.system("clear")
    print("==== Facebook Cookie Manager ====")
    print("Paste cookies (one per line). Type 'done' when finished.")
    while True:
        cookie = input("Cookie: ").strip()
        if cookie.lower() == "done":
            break
        token = get_token(cookie)
        if token:
            save_cookie(cookie)
            print("[✓] Valid cookie saved.")
        else:
            print("[x] Invalid or expired cookie.")
    input("\n[✓] Cookie saving done. Press Enter to return to main menu...")

def share_worker(api, payload, headers, cookies, i, total, url):
    global success_count, fail_count
    try:
        res = ses.post(api, data=payload, headers=headers, cookies=cookies)
        try:
            res_json = res.json()
            if 'id' in res_json:
                success_count += 1
                print(f"[✓] Shared {i + 1}/{total} on {url} | Success: {success_count} | Fail: {fail_count}", end='\r')
                log_result(f"SUCCESS: Share {i + 1}/{total} - {url} | ID: {res_json['id']}")
            else:
                fail_count += 1
                print(f"\n[x] Failed share {i + 1} on {url}")
                log_result(f"FAIL: {res_json}")
        except Exception as e:
            fail_count += 1
            print(f"\n[x] Error parsing response on share {i + 1} - {url}: {e}")
            log_result(f"ERROR: Share {i + 1}/{total} - {url} | Exception: {e}")
    except Exception as e:
        fail_count += 1
        print(f"\n[x] Network error on share {i + 1} - {url}: {e}")
        log_result(f"ERROR: Share {i + 1}/{total} - {url} | Exception: {e}")

def run_parallel_shares(post_url, token, cookie, headers, limit):
    share_api = "https://graph.facebook.com/me/feed"
    cookies = {"cookie": cookie}
    payload = {"link": post_url, "published": "false", "access_token": token}
    i = 0
    while i < limit:
        threads = []
        batch = min(5, limit - i)
        for j in range(batch):
            t = threading.Thread(target=share_worker, args=(share_api, payload, headers, cookies, i + j, limit, post_url))
            t.start()
            threads.append(t)
        for t in threads:
            t.join()
        i += batch
        time.sleep(random.uniform(1.5, 3.0))

def spam_share():
    os.system("clear")
    print("==== Facebook Spam Share Tool ====")

    try:
        with open(cookie_file, "r") as f:
            cookies = [c.strip() for c in f if c.strip()]
    except:
        print("[x] No cookies found. Use option [2] to login and save cookies.")
        return

    accounts = []
    print("[•] Validating cookies...\n")
    for idx, cookie in enumerate(cookies, 1):
        token = get_token(cookie)
        if token:
            user = ses.get(f"https://graph.facebook.com/me?fields=name&access_token={token}", cookies={"cookie": cookie}).json()
            name = user.get("name", "Unknown")
            print(f"[{idx}] ✅ {name}")
            accounts.append((token, cookie))
        else:
            print(f"[{idx}] ❌ Invalid cookie")

    if not accounts:
        print("[x] No valid accounts found.")
        return

    print("\nEnter multiple post URLs (one per line). Type 'done' to finish.")
    urls = []
    while True:
        link = input("Post URL: ").strip()
        if link.lower() == 'done':
            break
        if link:
            urls.append(link)

    if not urls:
        print("[x] No URLs provided.")
        return

    try:
        limit = int(input("Number of times to share each URL per account: "))
    except:
        print("[x] Invalid number.")
        return

    headers = {"user-agent": "Mozilla/5.0 (Linux; Android 10) Chrome/123.0.0.0 Mobile Safari/537.36"}
    jobs = []

    for token, cookie in accounts:
        for post_url in urls:
            job = threading.Thread(target=run_parallel_shares, args=(post_url, token, cookie, headers, limit))
            job.start()
            jobs.append(job)

    for job in jobs:
        job.join()

    print(f"\n[✓] Done. Total Success: {success_count} | Fail: {fail_count}")

def main():
    while True:
        os.system("clear")
        print("==== Facebook Spam Share Tool ====")
        print("[1] Start Share")
        print("[2] Add Facebook Cookies")
        print("[3] Exit")
        choice = input("Choose an option: ")
        if choice == "1":
            spam_share()
        elif choice == "2":
            manage_cookies()
        elif choice == "3":
            print("Goodbye.")
            break
        else:
            print("[x] Invalid choice.")
            time.sleep(1)

if __name__ == '__main__':
    #if check_approval():
        main()
        