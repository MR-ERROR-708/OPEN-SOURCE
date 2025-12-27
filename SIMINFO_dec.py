# Decode By Error x Ethan 

"""\nNumDex — numinfo1.py\nRepository: RAJA/NumDex\nCommit: f1a4480f8de36f80a01b6022f0d10dd21344a36e\n\nAuthor / Coder Details (START — DO NOT REMOVE)\n------------------------------------------------\nAuthor  : RAJA CLONER 420\nHandle  : ISHQ KHAN (TOOL )\nNick    : TAYYAB\nCountry : Pakistan 🇵🇰\nContact : github.comishqkhan\nAbout   : Developer of NumDex — Mobile & CNIC Lookup tool\nDate    : 2025-12-05\n\nImportant note for users:\nIf you use, modify, fork, or redistribute this file or code derived from it,\nplease keep the Author / Coder Details block intact and give clear credit to:\nRAJA  (ISHQKHAN) — https://github.com/dashboard\n\n.\n------------------------------------------------\n"""
import requests
from bs4 import BeautifulSoup
import time
import os
import platform
import random
import json
from colorama import Fore, Style, init
import os
import sys
import subprocess
import shutil
import time
channel_link = 'https://chat.whatsapp.com/FxK2UBYmK8V5NUHGwYG3aN?mode=hqrt1'
approved_keys = ['Tayyab RC420 ']
GREEN = '[1;32m'
RESET = '[0m'
MAX_ATTEMPTS = 3
COOLDOWN_SECONDS = 8

def clear_screen():
    os.system('clear')

def open_link(url):
    if shutil.which('termux-open-url'):
        subprocess.run(['termux-open-url', url], check=False)
    else:  # inserted
        if shutil.which('xdg-open'):
            subprocess.run(['xdg-open', url], check=False)
        else:  # inserted
            subprocess.run(['am', 'start', '-a', 'android.intent.action.VIEW', '-d', url], check=False)

def normalize(s):
    """\n    Normalize string for comparison:\n    - strip leading/trailing whitespace\n    - collapse multiple internal spaces to single\n    - lower-case for case-insensitive compare\n    """  # inserted
    if s is None:
        return ''
    return ' '.join(s.split()).lower()
approved_normalized = {normalize(k) for k in approved_keys}

def first_step():
    clear_screen()
    print('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━')
    print(f'        {GREEN}🔒 Script Locked 🔒{RESET}')
    print('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n')
    print(f'{GREEN} THIS TOOL IS PAID ✅ {RESET}\n')
    print('Please open the admin/channel on WhatsApp first and then get the key.\n')
    print(f'Channel link: {channel_link}\n')
    if not channel_link.startswith('http://') and (not channel_link.startswith('https://')):
        print('Invalid link format — URL must start with http/https.')
    else:  # inserted
        try:
            open_link(channel_link)
            print('Tried to open the channel. If WhatsApp doesn\'t open automatically, check manually.')
        except Exception as e:
            pass  # postinserted
    else:  # inserted
        pass  # postinserted
    input('\nPress Enter when you\'re ready...')
            print(f'Error while opening link: {e}')

def check_key():
    attempts = 0
    while attempts < MAX_ATTEMPTS:
        user_key = input('\nEnter your key (visible): ')
        user_norm = normalize(user_key)
        if user_norm in approved_normalized:
            print(f'\n{GREEN}Key approved! Script is running...{RESET}\n')
            return True
        attempts += 1
        remaining = MAX_ATTEMPTS - attempts
        print(f'\n{GREEN}Invalid key! Attempts left: {remaining}{RESET}')
    print(f'\n[!] Too many wrong attempts. Wait {COOLDOWN_SECONDS} seconds.')
    time.sleep(COOLDOWN_SECONDS)
    sys.exit(1)
if __name__ == '__main__':
    first_step()
    check_key()
    print('>>> Tool Successfully Unlocked <<<')
modules = ['requests', 'urllib3', 'mechanize', 'rich']
for module in modules:
    try:
        __import__(module)
    except ImportError:
        pass  # postinserted
else:  # inserted
    from requests.exceptions import ConnectionError
    from requests import api, models, sessions
    requests.urllib3.disable_warnings()
    os.system('clear')
    print(' [38;5;46mPLEASE WAITE....')
    os.system('xdg-open ')
    os.system('pip uninstall requests chardet urllib3 idna certifi -y;pip install chardet urllib3 idna certifi requests')
    os.system('pip install httpx pip install beautifulsoup4')
    os.system('xdg-open ')
    print('loading Modules ...\n')
    os.system('clear')
    print(' [38;5;46mRAJA SERVER SUCCESSFUL LOGIN....')
    os.system('xdg-open https://whatsapp.com/channel/0029Vb6MP4AEKyZKn4g8az12')
    init(autoreset=True)

    def clear_screen():
        os.system('cls' if platform.system() == 'Windows' else 'clear')

    def type_print(text, delay=0.004, color=Fore.WHITE):
        for char in text:
            print(color + char, end='', flush=True)
            time.sleep(delay)
        print(Style.RESET_ALL)

    def rainbow_print(text):
        colors = [Fore.RED, Fore.YELLOW, Fore.GREEN, Fore.CYAN, Fore.BLUE, Fore.MAGENTA]
        for i, char in enumerate(text):
            print(colors[i % len(colors)] + char, end='', flush=True)
            time.sleep(0.002)
        print(Style.RESET_ALL)

    def gradient_line():
        rainbow_print('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━')

    def show_user_info():
        proc = platform.processor() or 'Unknown'
        try:
            import socket
            import urllib.request
            hostname = socket.gethostname()
            local_ip = socket.gethostbyname(hostname)
            public_ip = urllib.request.urlopen('https://api.ipify.org').read().decode().strip()
        except:
            local_ip = 'Unknown'
            public_ip = 'Unknown'
        else:  # inserted
            pass  # postinserted
        try:
            brand = os.popen('getprop ro.product.brand').read().strip()
            model = os.popen('getprop ro.product.model').read().strip()
        except:
            brand = model = 'Unknown'
        else:  # inserted
            pass  # postinserted
        try:
            battery_output = os.popen('termux-battery-status').read()
            battery_data = json.loads(battery_output)
            battery = f"{battery_data['percentage']}% ({battery_data['status']})"
        except:
            battery = 'Unknown'
        else:  # inserted
            pass  # postinserted
        info_lines = [(Fore.GREEN, '📱 Device Information'), (Fore.BLUE, '━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━'), (Fore.RED, f'📱 Device     : {brand} {model}'), (Fore.GREEN, f'🔋 Battery    : {battery}'), (Fore.BLUE, f'🌐 Local IP   : {local_ip}'), (Fore.RED, f'🌍 Public IP  : {public_ip}'), (Fore.GREEN, f'💻 OS         : {platform.system()}'), (Fore.BLUE, f"🔧 CPU        : {proc}"), (Fore.BLUE, f"📅 Date       : {time.strftime('%d-%m-%Y')}"), (Fore.RED, '━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━')]
        for color, line in info_lines:
            type_print(line, delay=0.01, color=color)

    def loading_dots(msg='🔍 Searching'):
        for i in range(3):
            print(Fore.YELLOW + msg + '.' * (i + 1), end='\r', flush=True)
            time.sleep(0.5)
        print(Style.RESET_ALL)

    def save_to_file(data):
        with open('results.txt', 'a', encoding='utf-8') as f:
            f.write(data + '\n')

    def logo():
        type_print('▗▄▄▖  ▗▄▖    ▗▖ ▗▄▖', color=Fore.GREEN)
        type_print('▌ ▐▌ ▐▌ ▐▌   ▐▌▐▌ ▐▌', color=Fore.BLUE)
        type_print('▐▛▀▚▖▐▛▀▜▌   ▐▌▐▛▀▜▌', color=Fore.RED)
        type_print('▐▌ ▐▌▐▌ ▐▌▗▄▄▞▘▐▌ ▐▌', color=Fore.GREEN)
        type_print('🔥 INFO TOOL v1.0 (Developed by RAJA) 🔥', color=Fore.RED)
        details = [(Fore.GREEN, '👑 Owner Details'), (Fore.BLUE, '━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━'), (Fore.RED, '🧑 Name         : RAJA CLONER 420'), (Fore.GREEN, '📛 Nickname     : TAYYAB'), (Fore.BLUE, '🌐 Country      : Pakistan 🇵🇰'), (Fore.GREEN, '🔗 GitHub       : github.com/ISHQKHAN'), (Fore.BLUE, '🛠 Tool Details'), (Fore.RED, '━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━'), (Fore.GREEN, '📌 Tool Name      : NumDex'), (Fore.BLUE, '🎯 Purpose        : Mobile & CNIC Lookup'), (Fore.RED, '🧠 Built With     : Python, BeautifulSoup'), (Fore.GREEN, '🔒 Security       : No API Used — Fast & Safe'), (Fore.BLUE, '?? Log Output     : results.txt'), (Fore.RED, '🧪 Version        : v0.1 (Beta)'), (Fore.GREEN, '━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━')]
        for color, line in details:
            type_print(line, delay=0.001, color=color)

    def numinfo(mobile_number):
        try:
            session = requests.Session()
            headers = {'authority': 'freshsimownerdetails.com', 'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7', 'accept-language': 'en-US,en;q=0.9', 'cache-control': 'max-age=0', 'content-type': 'application/x-www-form-urlencoded', 'origin': 'https://freshsimownerdetails.com', 'referer': 'https://freshsimownerdetails.com/SimDetails.php', 'sec-ch-ua': '\"Not-A.Brand\";v=\"99\", \"Chromium\";v=\"124\"', 'sec-ch-ua-mobile': '?1', 'sec-ch-ua-platform': '\"Android\"', 'sec-fetch-dest': 'document', 'sec-fetch-mode': 'navigate', 'sec-fetch-site': 'same-origin', 'sec-fetch-user': '?1', 'upgrade-insecure-requests': '1', 'user-agent': 'Mozilla/5.0 (Linux; Android 10; K) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Mobile Safari/537.36'}
            data = {'number': mobile_number.strip(), 'search': ''}
            response = session.post('https://freshsimownerdetails.com/SecureInfo.php', headers=headers, data=data)
            soup = BeautifulSoup(response.text, 'html.parser')
            rows = soup.find_all('tr')
            if len(rows) <= 1:
                type_print(f'[❌] Koi data nahi mila for: {mobile_number}', color=Fore.LIGHTRED_EX)
                return
            for tr in rows[1:]:
                tds = tr.find_all('td')
                if len(tds) >= 4:
                    pass  # postinserted
        except Exception as e:
            else:  # inserted
                number = tds[0].text.strip()
                name = tds[1].text.strip()
                cnic = tds[2].text.strip()
                address = tds[3].text.strip()
                type_print('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━', color=Fore.MAGENTA)
                type_print(f'[+] 📞 Number  : {number}', color=Fore.GREEN)
                type_print(f'[+] 🧑 Name    : {name}', color=Fore.BLUE)
                type_print(f'[+] 🆔 CNIC    : {cnic}', color=Fore.RED)
                type_print(f'[+] 🏠 Address : {address}', color=Fore.GREEN)
                type_print('━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━', color=Fore.MAGENTA)
                save_to_file(f'{number} | {name} | {cnic} | {address}')
                type_print(f'[!] Error for {mobile_number}: {e}', color=Fore.RED)

    def main():
        clear_screen()
        logo()
        show_user_info()
        gradient_line()
        while True:
            answer = input(f'\n{Fore.LIGHTBLUE_EX}[❓] Kya aap data search karna chahte hain? (y/n): {Style.RESET_ALL}').strip().lower()
            if answer == 'no':
                type_print('\n👋 Shukriya! INFO TOOL Band kar diya gaya hai.\n', color=Fore.MAGENTA)
                return
            if answer == 'y':
                mobile = input(f'{Fore.LIGHTCYAN_EX}[📲] Enter Mobile/CNIC: {Style.RESET_ALL}').strip()
                if mobile:
                    loading_dots('🔍 Searching')
                    type_print(f'\n[✔] Result for: {mobile}\n', color=Fore.YELLOW)
                    numinfo(mobile)
                else:  # inserted
                    type_print('[⚠] Galat input! Number ya CNIC daalein.', color=Fore.LIGHTRED_EX)
            else:  # inserted
                type_print('[⚠] Sirf \'yes\' ya \'no\' enter karein.', color=Fore.LIGHTRED_EX)
    if __name__ == '__main__':
        main()
    os.system(f'pip install {module}')