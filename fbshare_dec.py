# Decode By Error x Ethan 

import os
import re
import sys
import time
import json
import random
import requests
from datetime import datetime
from time import sleep
from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.table import Table
from rich.prompt import Prompt
console = Console()
DELAY_PER_SHARE = 0.5
COOKIES_STORE = 'cookies_list.txt'
TOKENS_STORE = 'tokens_list.json'
USER_AGENTS = ['Mozilla/5.0 (Linux; Android 3.0) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/99.0.4844.66 Mobile Safari/537.36', 'Mozilla/5.0 (Linux; Android 5.0; SM-G900P Build/LRX21T) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/43.0.2357.121 Mobile Safari/537.36', 'Mozilla/5.0 (iPhone; CPU iPhone OS 12_2 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/12.1 Mobile/15E148 Safari/604.1', 'Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/93.0.4577.63 Safari/537.36']
session_accounts = []

def neon_banner():
    banner_lines = ['  ███████╗██████╗ ██████╗  █████╗ ██████╗ ', '  ██╔════╝██╔══██╗██╔══██╗██╔══██╗██╔══██╗', '  █████╗  ██████╔╝██████╔╝███████║██████╔╝', '  ██╔══╝  ██╔══██╗██╔═══╝ ██╔══██║██╔══██╗', '  ██║     ██║  ██║██║     ██║  ██║██║  ██║', '  ╚═╝     ╚═╝  ╚═╝╚═╝     ╚═╝  ╚═╝╚═╝  ╚═╝']
    text = '\n'.join(banner_lines)
    panel = Panel(Text(text, style='bold magenta'), title='[bold cyan]FB SHARE PRO[/bold cyan]', subtitle='by Fahad Mohammad', padding=(1, 2))
    console.print(panel)

def status_success(msg):
    console.print(f'[bold cyan]>[/bold cyan] [bold green]{msg}[/bold green]')

def status_fail(msg):
    console.print(f'[bold cyan]>[/bold cyan] [bold red]{msg}[/bold red]')

def small_info_panel(name, uid, ip, now_str):
    t = Table.grid(expand=True)
    t.add_column(justify='left')
    t.add_column(justify='left')
    t.add_row('[bold cyan]User:[/bold cyan]', f'[bold green]{name}[/bold green]')
    t.add_row('[bold cyan]ID:[/bold cyan]', f'[bold green]{uid}[/bold green]')
    t.add_row('[bold cyan]IP:[/bold cyan]', f'[bold green]{ip}[/bold green]')
    t.add_row('[bold cyan]Time:[/bold cyan]', f'[bold green]{now_str}[/bold green]')
    console.print(Panel(t, title='[bold yellow]Session Info[/bold yellow]', style='grey37'))

def persist_cookies(tokens_list):
    """\n    Save cookies and tokens to files for reuse.\n    tokens_list: list of dicts {\"cookie\",\"token\",\"name\",\"id\"}\n    """  # inserted
    try:
        with open(COOKIES_STORE, 'w') as f:
            pass  # postinserted
    except Exception:
            for it in tokens_list:
                f.write(it['cookie'].strip().replace('\n', '') + '\n')
            else:  # inserted
                try:
                    with open(TOKENS_STORE, 'w') as f:
                        pass  # postinserted
                except Exception:
                        json.dump(tokens_list, f, indent=2)
            pass
        else:  # inserted
            pass
            return None
        else:  # inserted
            pass

def load_persisted():
    """Load persisted cookies/tokens if available; returns list"""  # inserted
    loaded = []
    if os.path.exists(TOKENS_STORE):
        try:
            with open(TOKENS_STORE, 'r') as f:
                pass  # postinserted
        except Exception:
                loaded = json.load(f)
    else:  # inserted
        pass  # postinserted
    if not loaded and os.path.exists(COOKIES_STORE):
        try:
            with open(COOKIES_STORE, 'r') as f:
                pass  # postinserted
        except Exception:
                lines = [l.strip() for l in f if l.strip()]
                    for cookie in lines:
                        t = validate_cookie_and_get_info(cookie)
                        if t:
                            loaded.append(t)
                else:  # inserted
                    return loaded
                loaded = []
                break

def extract_token_from_text(text):
    """Search for EAAG... token-like patterns"""  # inserted
    m = re.search('(EAAG\\w+)', text)
    return m.group(1) if m else None

def validate_cookie_and_get_info(cookie_value):
    """\n    Given a raw cookie string, attempt to fetch business.facebook.com and extract token + basic info.\n    Returns dict {\"cookie\",\"token\",\"name\",\"id\"} on success, else None.\n    """  # inserted
    headers = {'User-Agent': random.choice(USER_AGENTS), 'Accept-Language': 'en-US,en;q=0.9'}
    cookies = {'cookie': cookie_value}
    try:
        r = requests.get('https://business.facebook.com/business_locations', headers=headers, cookies=cookies, timeout=12)
        token = extract_token_from_text(r.text)
        if not token:
            return
    except Exception:
        pass  # postinserted
    else:  # inserted
        try:
            resp = requests.get(f'https://graph.facebook.com/me?fields=name&access_token={token}', cookies=cookies, timeout=8)
            name = resp.json().get('name', 'Unknown')
            uid = requests.get(f'https://graph.facebook.com/me/?access_token={token}', cookies=cookies, timeout=8).json().get('id', 'Unknown')
        except Exception:
            pass  # postinserted
        else:  # inserted
            return {'cookie': cookie_value, 'token': token, 'name': name, 'id': uid}
            name = 'Unknown'
            uid = 'Unknown'
            return None
        else:  # inserted
            pass

def add_cookies_interactive():
    console.print(Panel('Add cookies — paste multiple cookies separated by newlines.\nOr type a path to a file containing cookies (one per line).', title='[bold yellow]Add Cookies[/bold yellow]'))
    data = Prompt.ask('Paste cookies (or enter file path). Finish input with an empty line (press enter twice)')
    cookies_raw = []
    if os.path.exists(data):
        try:
            with open(data, 'r') as f:
                pass  # postinserted
        except Exception as e:
                cookies_raw = [l.strip() for l in f if l.strip()]
    else:  # inserted
        if '\n' in data:
            cookies_raw = [l.strip() for l in data.splitlines() if l.strip()]
        else:  # inserted
            if ',' in data and 'cookie=' not in data.lower():
                cookies_raw = [s.strip() for s in data.split(',') if s.strip()]
            else:  # inserted
                cookies_raw = [data.strip()]
    if not cookies_raw:
        status_fail('No cookies detected.')
        return
    console.print(f'[bold cyan]Attempting to validate {len(cookies_raw)} cookies...[/bold cyan]')
    added = 0
    for ck in cookies_raw:
        validated = validate_cookie_and_get_info(ck)
        if validated:
            if any((existing['cookie'] == validated['cookie'] for existing in session_accounts)):
                status_fail(f"Cookie already added: {validated.get('name', 'Unknown')}")
        status_fail(f'Failed to read file: {e}')

def view_cookies():
    if not session_accounts:
        status_fail('No cookies loaded.')
        return
    t = Table(title='Validated Cookies', show_lines=True)
    t.add_column('Index', justify='right')
    t.add_column('Name')
    t.add_column('ID')
    t.add_column('Cookie (truncated)')
    for i, acc in enumerate(session_accounts, 1):
        ck_trunc = acc['cookie'][:60] + '...' if len(acc['cookie']) > 60 else acc['cookie']
        t.add_row(str(i), str(acc.get('name', 'Unknown')), str(acc.get('id', 'Unknown')), ck_trunc)
    console.print(t)

def remove_cookie():
    if not session_accounts:
        status_fail('No cookies loaded.')
        return
    view_cookies()
    idx = Prompt.ask('Enter index to remove (or \'all\' to clear)', default='')
    if not idx:
        return
    if idx.lower() == 'all':
        session_accounts.clear()
        try:
            os.remove(COOKIES_STORE)
        except Exception:
            pass  # postinserted
        else:  # inserted
            try:
                os.remove(TOKENS_STORE)
        except Exception:
            else:  # inserted
                status_success('All cookies cleared.')
                return
    else:  # inserted
        try:
            i = int(idx) - 1
            if i < 0 or i >= len(session_accounts):
                status_fail('Index out of range.')
                return
            removed = session_accounts.pop(i)
            persist_cookies(session_accounts)
            status_success(f"Removed: {removed.get('name', 'Unknown')} (ID: {removed.get('id', 'Unknown')})")
    except Exception:
        pass
    else:  # inserted
        pass
        pass
    else:  # inserted
        pass
            status_fail('Invalid input.')

def bot_share_round_robin():
    if not session_accounts:
        status_fail('No validated cookies available. Add/load cookies first.')
        return
    try:
        ip = requests.get('https://api.ipify.org', timeout=8).text
    except Exception:
        pass  # postinserted
    else:  # inserted
        now_str = datetime.now().strftime('%A, %d %B %Y %H:%M:%S')
        small_info_panel(session_accounts[0].get('name', 'Unknown'), session_accounts[0].get('id', 'Unknown'), ip, now_str)
        console.print(f'[bold cyan]Using {len(session_accounts)} account(s) in round-robin mode.[/bold cyan]\n')
        console.print('[bold magenta][01][/bold magenta] FRA ACCOUNT    [bold magenta][02][/bold magenta] FRA PAGES')
        console.print('[bold magenta][03][/bold magenta] SPA ACCOUNT    [bold magenta][04][/bold magenta] SPA PAGES\n')
        _ = Prompt.ask('Choose (this script treats types the same as original, press Enter to continue)', default='')
        link = Prompt.ask('Enter the post URL (link)')
        try:
            jumlah = int(Prompt.ask('Enter how many shares (total across all accounts)'))
    except Exception:
        else:  # inserted
            console.print(Panel(f'[bold green]Ready to share[/bold green]\nLink: {link}\nTotal Shares: {jumlah}\nDelay per share: {DELAY_PER_SHARE}s\nAccounts: {len(session_accounts)}', title='[bold yellow]Share Summary[/bold yellow]'))
            header_template = {'authority': 'graph.facebook.com', 'cache-control': 'max-age=0', 'sec-ch-ua-mobile': '?0'}
            sent = 0
            start_time = datetime.now()
            account_count = len(session_accounts)
            try:
                i = 0
                while sent < jumlah:
                    acc = session_accounts[i % account_count]
                    token = acc['token']
                    cok_val = acc['cookie']
                    header = header_template.copy()
                    header['user-agent'] = random.choice(USER_AGENTS)
                    cookies = {'cookie': cok_val}
                    sent += 1
        except KeyboardInterrupt:
                else:  # inserted
                    try:
                        payload_url = f'https://graph.facebook.com/v13.0/me/feed?link={link}&published=0&access_token={token}'
                        post = requests.post(payload_url, headers=header, cookies=cookies, timeout=15)
                        data = post.text
                        if '\"id\"' in data:
                            elapsed = str(datetime.now() - start_time).split('.')[0]
                            console.print(f"[bold cyan][{sent}/{jumlah}][/bold cyan] [bold green]Shared via {acc.get('name', 'Unknown')} (ID: {acc.get('id', 'Unknown')}) — elapsed {elapsed}[/bold green]")
        except requests.exceptions.RequestException as e:
                        else:  # inserted
                            try:
                                j = post.json()
                                message = j.get('error', {}).get('message', str(j))
        except Exception:
                            else:  # inserted
                                status_fail(f"Share failed with account {acc.get('name', 'Unknown')}: {message}")
                                if 'Invalid' in data or 'invalid' in data.lower() or 'Session' in message:
                                    status_fail(f"Detected invalid cookie for {acc.get('name', 'Unknown')}. Removing account.")
                                    session_accounts.pop(i % account_count)
                                    account_count = len(session_accounts)
                                    if account_count == 0:
                                        status_fail('All accounts invalidated. Aborting.')
                                        break
                                else:  # inserted
                                    i -= 1
                        time.sleep(DELAY_PER_SHARE)
                        i += 1
        status_success(f'Finished. Total attempted: {sent}')
    else:  # inserted
        persist_cookies(session_accounts)
        ip = 'N/A'
        status_fail('Invalid number. Aborting.')
        return
        message = data[:120]
        status_fail(f"Network error on attempt {sent} with account {acc.get('name', 'Unknown')}: {e}")
        time.sleep(1)
        console.print()
        status_fail('Interrupted by user.')
    except Exception as e:
        status_fail(f'Unexpected error: {e}')

def main_menu():
    os.system('clear')
    neon_banner()
    console.print('\n[bold]1.[/bold] Add cookies (paste or load file)')
    console.print('[bold]2.[/bold] View cookies')
    console.print('[bold]3.[/bold] Remove cookie / Clear all')
    console.print('[bold]4.[/bold] Start auto-share (round-robin)')
    console.print('[bold]5.[/bold] Exit\n')
    cmd = Prompt.ask('Choose', choices=['1', '2', '3', '4', '5'], default='4')
    if cmd == '1':
        add_cookies_interactive()
        sleep(1)
        main_menu()
    else:  # inserted
        if cmd == '2':
            view_cookies()
            Prompt.ask('\nPress Enter to return to menu', default='')
            main_menu()
        else:  # inserted
            if cmd == '3':
                remove_cookie()
                sleep(1)
                main_menu()
            else:  # inserted
                if cmd == '4':
                    bot_share_round_robin()
                    Prompt.ask('\nPress Enter to return to menu', default='')
                    main_menu()
                else:  # inserted
                    console.print('[bold cyan]Goodbye — stay safe.[/bold cyan]')
                    sys.exit(0)
if __name__ == '__main__':
    try:
        loaded = load_persisted()
        if loaded:
            session_accounts.extend(loaded)
    except Exception:
        pass  # postinserted
    else:  # inserted
        try:
            main_menu()
    except Exception as e:
        pass  # postinserted
    pass
else:  # inserted
    pass
    status_fail(f'Fatal error: {e}')
    sys.exit(1)