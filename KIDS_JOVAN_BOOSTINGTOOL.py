# Decode By Error x Ethan
# Kids Jovan Boosting Tool 
# Scammer Jovan Reguya

import base64
import json
import os
import platform
import random
import re
import string
import sys
import time
import uuid
import requests
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
purple = '[1;35m'
violet_chu = '[1;35m'
darkblue = '[34m'
green = '[1;32m'
red = '[1;31m'
yellow = '[1;33m'
skyblue = '[1;36m'
blue = '[1;34m'
lightblue = '[38;5;81m'
hotpink = '[38;5;197m'
light_magenta = '[38;5;174m'
white = '[1;37m'
lavender = '[38;5;189m'
rasp = '[38;5;22m'
darkblue = '[34m'
green = '[1;32m'
red = '[1;31m'
yellow = '[1;33m'
skyblue = '[1;36m'
blue = '[1;34m'
lightblue = '[38;5;81m'
white = '[1;37m'
purple = '[1;35m'
violet_chu = '[1;35m'
darkblue = '[34m'
green = '[1;32m'
red = '[1;31m'
yellow = '[1;33m'
skyblue = '[1;36m'
blue = '[1;34m'
lightblue = '[38;5;81m'
hotpink = '[38;5;197m'
light_magenta = '[38;5;174m'
white = '[1;37m'
lavender = '[38;5;189m'
rasp = '[38;5;22m'
darkblue = '[34m'
green = '[1;32m'
red = '[1;31m'
yellow = '[1;33m'
skyblue = '[1;36m'
blue = '[1;35m'
lightblue = '[38;5;81m'
white = '[1;37m'
dark_violet = '[38;5;91m'

def get_combined_data(url):
    """\n    Fetch the response from the given URL and extract the `actrs` number and `post_id`.\n    Combine these values and return the result.\n\n    Args:\n        url (str): The URL to fetch data from.\n\n    Returns:\n        str: The combined string of `actrs` number and `post_id`, or an error message.\n    """  # inserted
    headers = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36', 'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7', 'cache-control': 'max-age=0', 'dpr': '2', 'viewport-width': '980', 'sec-ch-ua': '\"Google Chrome\";v=\"131\", \"Chromium\";v=\"131\", \"Not_A Brand\";v=\"24\"', 'sec-ch-ua-mobile': '?0', 'sec-ch-ua-platform': '\"Linux\"', 'sec-ch-ua-platform-version': '\"\"', 'sec-ch-ua-model': '\"\"', 'sec-ch-ua-full-version-list': '\"Google Chrome\";v=\"131.0.6778.104\", \"Chromium\";v=\"131.0.6778.104\", \"Not_A Brand\";v=\"24.0.0.0\"', 'sec-ch-prefers-color-scheme': 'light', 'upgrade-insecure-requests': '1', 'sec-fetch-site': 'same-origin', 'sec-fetch-mode': 'navigate', 'sec-fetch-user': '?1', 'sec-fetch-dest': 'document', 'en-US,en;q=0.9': {'accept-language': 'u=0, i', 'priority': 'sb=fuZTZ8Zyl9dXj5TFodlxDrGD; dpr=2; wd=980x1628; datr=fuZTZxL-gtbBjTkfeBq-VVDZ'}}
    try:
        response = requests.get(url, headers=headers).text
        actrs_match = re.search('\"actrs\\\\\":\\\\\"(\\d+)\\\\\"', response)
        actrs_number = actrs_match.group(1) if actrs_match else None
        post_id_match = response.split('\"post_id\":\"')[1].split('\"')[0] if '\"post_id\":\"' in response else None
        if actrs_number and post_id_match:
            return f'{actrs_number}_{post_id_match}'
        if not actrs_number:
            return 'actrs number not found!'
    except Exception as e:
        pass  # postinserted
    else:  # inserted
        if not post_id_match:
            return 'post_id not found!'
            return f'An error occurred: {str(e)}'

def extractShir(url):
    """\n    Fetch the response from the given URL and extract the `actrs` number and `post_id`.\n    Combine these values and return the result.\n\n    Args:\n        url (str): The URL to fetch data from.\n\n    Returns:\n        str: The combined string of `actrs` number and `post_id`, or an error message.\n    """  # inserted
    headers = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36', 'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7', 'cache-control': 'max-age=0', 'dpr': '2', 'viewport-width': '980', 'sec-ch-ua': '\"Google Chrome\";v=\"131\", \"Chromium\";v=\"131\", \"Not_A Brand\";v=\"24\"', 'sec-ch-ua-mobile': '?0', 'sec-ch-ua-platform': '\"Linux\"', 'sec-ch-ua-platform-version': '\"\"', 'sec-ch-ua-model': '\"\"', 'sec-ch-ua-full-version-list': '\"Google Chrome\";v=\"131.0.6778.104\", \"Chromium\";v=\"131.0.6778.104\", \"Not_A Brand\";v=\"24.0.0.0\"', 'sec-ch-prefers-color-scheme': 'light', 'upgrade-insecure-requests': '1', 'sec-fetch-site': 'same-origin', 'sec-fetch-mode': 'navigate', 'sec-fetch-user': '?1', 'sec-fetch-dest': 'document', 'en-US,en;q=0.9': {'accept-language': 'u=0, i', 'priority': 'sb=fuZTZ8Zyl9dXj5TFodlxDrGD; dpr=2; wd=980x1628; datr=fuZTZxL-gtbBjTkfeBq-VVDZ'}}
    try:
        response = requests.get(url, headers=headers).text
        actrs_match = re.search('\"actrs\\\\\":\\\\\"(\\d+)\\\\\"', response)
        actrs_number = actrs_match.group(1) if actrs_match else None
        post_id_match = response.split('\"post_id\":\"')[1].split('\"')[0] if '\"post_id\":\"' in response else None
        if actrs_number and post_id_match:
            return (actrs_number, post_id_match)
        '''Decompiler error: line too long for translation. Please decompile this statement manually.'''
            return 'actrs number not found!'
    except Exception as e:
        else:  # inserted
            if not post_id_match:
                return 'post_id not found!'
            return f'An error occurred: {str(e)}'

def get_combined_data(url):
    """\n    Fetch the response from the given URL and extract the `actrs` number and `post_id`.\n    Combine these values and return the result.\n\n    Args:\n        url (str): The URL to fetch data from.\n\n    Returns:\n        str: The combined string of `actrs` number and `post_id`, or an error message.\n    """  # inserted
    headers = {'User-Agent': 'Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36', 'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.7', 'cache-control': 'max-age=0', 'dpr': '2', 'viewport-width': '980', 'sec-ch-ua': '\"Google Chrome\";v=\"131\", \"Chromium\";v=\"131\", \"Not_A Brand\";v=\"24\"', 'sec-ch-ua-mobile': '?0', 'sec-ch-ua-platform': '\"Linux\"', 'sec-ch-ua-platform-version': '\"\"', 'sec-ch-ua-model': '\"\"', 'sec-ch-ua-full-version-list': '\"Google Chrome\";v=\"131.0.6778.104\", \"Chromium\";v=\"131.0.6778.104\", \"Not_A Brand\";v=\"24.0.0.0\"', 'sec-ch-prefers-color-scheme': 'light', 'upgrade-insecure-requests': '1', 'sec-fetch-site': 'same-origin', 'sec-fetch-mode': 'navigate', 'sec-fetch-user': '?1', 'sec-fetch-dest': 'document', 'en-US,en;q=0.9': {'accept-language': 'u=0, i', 'priority': 'sb=fuZTZ8Zyl9dXj5TFodlxDrGD; dpr=2; wd=980x1628; datr=fuZTZxL-gtbBjTkfeBq-VVDZ'}}
    try:
        response = requests.get(url, headers=headers).text
        actrs_match = re.search('\"actrs\\\\\":\\\\\"(\\d+)\\\\\"', response)
        actrs_number = actrs_match.group(1) if actrs_match else None
        post_id_match = response.split('\"post_id\":\"')[1].split('\"')[0] if '\"post_id\":\"' in response else None
        if actrs_number and post_id_match:
            return f'{actrs_number}_{post_id_match}'
        if not actrs_number:
            return 'actrs number not found!'
    except Exception as e:
        pass  # postinserted
    else:  # inserted
        if not post_id_match:
            return 'post_id not found!'
    else:  # inserted
        return None
            return f'An error occurred: {str(e)}'
import random

def generate_random_ua():
    Idea India = ['AT&T', 'Orange France', 'Telia Sweden', 'Vodafone Italy', 'Sky Mobile', 'Proximus Belgium', 'Movistar Spain', 'Tele2 Netherlands', 'Vodafone Spain', 'Telekom Deutschland', 'Eir Ireland', 'KPN Netherlands', 'Three Ireland', 'Telekom Austria', 'Telia Sweden', 'Vodafone Italy', 'Sky Mobile', 'Proximus Belgium', 'Movistar Spain', 'Tele2 Netherlands', 'Vodafone Spain', 'Telekom Deutschland', 'Eir Ireland', 'KPN Netherlands', 'Three Ireland', 'Telekom Austria', 'China Mobile', 'NTT Docomo', 'KT Corporation', 'Singtel', 'AIS Thailand', 'Viettel', 'Smart Communications', 'PTCL Pakistan', 'Grameenphone Bangladesh', 'Nepal Telecom', 'MTN Nigeria', 'T-Mobile USA', 'Verizon Wireless', 'Rogers Canada', 'O2 United Kingdom', 'Telstra Australia', 'TIM Brazil', 'Vivo India', 'Telenor Norway', 'Mobilink Pakistan', 'Bell Canada', 'Etisalat UAE', 'Claro Mexico', 'Orange Spain', 'Vodafone Portugal',
    '''Decompiler error: line too long for translation. Please decompile this statement manually.'''
    fbcr1 = random.choice(fbcr_values)
    fbcr2 = random.choice(fbcr_values)
    fbcr3 = random.choice(fbcr_values)
    fbcr4 = random.choice(fbcr_values)
    fbcr5 = random.choice(fbcr_values)
    fbcr6 = random.choice(fbcr_values)
    fbcr7 = random.choice(fbcr_values)
    fbcr8 = random.choice(fbcr_values)
    fbcr9 = random.choice(fbcr_values)
    fbcr10 = random.choice(fbcr_values)
    fbmf1 = random.choice(list(fbmf_fbdv_dict.keys()))
    fbmf2 = random.choice(list(fbmf_fbdv_dict.keys()))
    fbmf3 = random.choice(list(fbmf_fbdv_dict.keys()))
    fbmf4 = random.choice(list(fbmf_fbdv_dict.keys()))
    fbmf5 = random.choice(list(fbmf_fbdv_dict.keys()))
    fbmf6 = random.choice(list(fbmf_fbdv_dict.keys()))
    fbmf7 = random.choice(list(fbmf_fbdv_dict.keys()))
    fbmf8 = random.choice(list(fbmf_fbdv_dict.keys()))
    fbmf9 = random.choice(list(fbmf_fbdv_dict.keys()))
    fbmf10 = random.choice(list(fbmf_fbdv_dict.keys()))
    fbdv1 = random.choice(fbmf_fbdv_dict[fbmf1])
    fbdv2 = random.choice(fbmf_fbdv_dict[fbmf2])
    fbdv3 = random.choice(fbmf_fbdv_dict[fbmf3])
    fbdv4 = random.choice(fbmf_fbdv_dict[fbmf4])
    fbdv5 = random.choice(fbmf_fbdv_dict[fbmf5])
    fbdv6 = random.choice(fbmf_fbdv_dict[fbmf6])
    fbdv7 = random.choice(fbmf_fbdv_dict[fbmf7])
    fbdv8 = random.choice(fbmf_fbdv_dict[fbmf8])
    fbdv9 = random.choice(fbmf_fbdv_dict[fbmf9])
    fbdv10 = random.choice(fbmf_fbdv_dict[fbmf10])
    return '[FBAN/FB4A;FBAV/' + str(random.randint(199, 399)) + '.0.0.' + str(random.randint(1, 9)) + '.' + str(random.randint(99, 199)) + ';FBBV/' + str(random.randint(111111111, 999999999)) + ';FBDM/{density=' + str(random.randint(2, 3)) + '.' + str(random.randint(199, 399)) + '};FBLC/en_US;FBRV/' + str(random.randint(0, 5)) + ',width=1080,height=' + str(random.randint(99, 199)) + ';FBCR/' + fbcr1 + ';FBMF/' + fbmf1 + ';FBBD/' + fbmf1 + ';FBPN/com.facebook.katana;FBDV/' + fbdv1 + ';FBSV/' + str(random.randint(9, 12)) + ';FBOP/1;FBCA/arm64-v8a:]'
fbav = f'{random.randint(111, 999)}.0.0.{random.randint(11, 99)}.{random.randint(111, 999)}'
fbbv = str(random.randint(111111111, 999999999))
fbrv = '0'
random_seed = random.Random()
adid = ''.join(random_seed.choices(string.hexdigits, k=16))
ua_bgraph = '[FBAN/FB4A;FBAV/' + str(random.randint(49, 66)) + '.0.0.' + str(random.randrange(20, 49)) + str(random.randint(11, 99)) + ';FBBV/' + str(random.randint(11111111, 77777777)) + ';' + '[FBAN/FB4A;FBAV/' + fbav + ';FBBV/' + fbbv + ';FBDM/{density=3.0,width=1080,height=2107};FBLC/fr_FR;FBRV/' + fbrv + ';FBCR/Ooredoo TN;FBMF/HUAWEI;FBBD/HUAWEI;FBPN/com.facebook.katana;FBDV/MAR-LX1M;FBSV/9;FBOP/1;FBCA/arm64-v8a:]'

def clear_screen():
    if 'termux' in platform.system().lower():
        os.system('clear')
    else:  # inserted
        if platform.system().lower() == 'windows':
            os.system('cls')
        else:  # inserted
            os.system('clear')

def generate_user_agent():
    fbav = f'{random.randint(111, 999)}.0.0.{random.randint(11, 99)}.{random.randint(111, 999)}'
    fbbv = str(random.randint(111111111, 999999999))
    fbrv = '0'
    random_seed = random.Random()
    adid = ''.join(random_seed.choices(string.hexdigits, k=16))
    device = random.choice(['HUAWEI MAR-LX1M', 'Samsung SM-G960F', 'OnePlus GM1913'])
    fbav_version = str(random.randint(49, 150))
    fbbv_version = str(random.randint(11111111, 77777777))
    carrier = random.choice(['Ooredoo TN', 'Orange', 'Vodafone', 'T-Mobile'])
    ua_bgraph = f"[FBAN/FB4A;FBAV/{fbav_version}.0.0.{random.randrange(20, 49)}.{random.randint(11, 99)};FBBV/{fbbv_version};[FBAN/FB4A;FBAV/{fbav};FBBV/{fbbv};FBDM/{density=3.0,width=1080,height=2107};FBLC/fr_FR;FBRV/{fbrv};FBCR/{carrier};FBMF/{device.split(' ')[0]};FBBD/{device.split(' ')[0]};FBPN/com.facebook.katana;FBDV/{device};FBSV/9;FBOP/1;FBCA/arm64-v8a:]"
    return ua_bgraph

def generate_facebook_cookie(response):
    """\n    Generates a properly formatted Facebook cookie string from the login API response.\n    """  # inserted
    cookies = []
    if 'session_cookies' in response:
        for cookie in response['session_cookies']:
            cookies.append(f"{cookie['name']}={cookie['value']}")
    import base64
    import os
    sb = base64.b64encode(os.urandom(18)).decode().replace('=', '').replace('+', '_').replace('/', '-')
    cookies.insert(0, f'sb={sb}')
    return ';'.join(cookies)

def bgraph(uid, pw, path_file, extract_type, success_count, existing_uids):
    gene = generate_random_ua()
    accessToken = '350685531728|62f8ce9f74b12f84c123cc23437a4a32'
    data = {'method': 'auth.login', 'fb_api_caller_class': 'com.facebook.account.login.protocol.Fb4aAuthHandler', 'api_key': 'fc0a7caa49b192f64f6f5a6d9643bb28', 'email': uid, 'password': pw, 'access_token': accessToken, 'credentials_type': 'device_based_login_password', 'source': 'device_based_login', 'error_detail_type': 'button_with_disabled', 'format': 'json', 'generate_session_cookies': '1', 'generate_analytics_claim': '1', 'generate_machine_id': '1', 'family_device_id': str(uuid.uuid4()), 'advertiser_id': str(uuid.uuid4()), 'locale': 'fr_DZ', 'client_country_code': 'US', 'device_id': str(uuid.uuid4()), 'method': 'auth.login', 'fb_api_req_friendly_name': 'authenticate', 'fb_api_caller_class': 'com.facebook.account.login.protocol.Fb4aAuthHandler'}
    headers = {'x-fb-connection-bandwidth': str(random.randint(20000000, 30000000)), 'X-FB-Connection-Type': 'WIFI', 'X-Tigon-Is-Retry': 'False', 'x-fb-session-id': 'nid=jiZ+yNNBgbwC;pid=Main;tid=132;nc=1;fc=0;bc=0;cid=fc0a7caa49b192f64f6f5a6d9643bb28', 'x-fb-device-group': '5120', 'X-FB-Friendly-Name': 'ViewerReactionsMutation', 'X-FB-Request-Analytics-Tags': 'graphservice', 'X-FB-HTTP-Engine': 'Liger', 'X-FB-Client-IP': 'True', 'X-FB-Server-Cluster': 'True', 'x-fb-connection-token': '62f8ce9f74b12f84c123cc23437a4a32', 'x-fb-connection-quality': 'EXCELLENT', 'user-agent': gene, 'accept-encoding': 'gzip, deflate'}
    if uid in existing_uids:
        print(f'     {yellow}[INFO] ACCOUNT --> {uid} already exists.')
        print('───────────────────────────────────────────────────────────────')
        return
    try:
        response = requests.post('https://b-graph.facebook.com/auth/login?include_headers=false&decode_body_json=false&streamable_json_response=true', data=data, headers=headers, allow_redirects=False).json()
        if 'session_key' in response:
            token = response.get('access_token')
            if token:
                with open(path_file, 'a') as f:
                    pass  # postinserted
    except Exception as e:
                    f.write(f'{uid}|{token}\n')
                        cookie = generate_facebook_cookie(response)
                        cookie_path = path_file.replace('ACCOUNT.txt', 'ACCOUNTCOOKIE.txt').replace('PAGES.txt', 'PAGESCOOKIE.txt')
                        with open(cookie_path, 'a') as f_cookie:
                            f_cookie.write(f'{uid}|{cookie}\n')
                                print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
                                print(f'     {green}[SUCCESS]: {violet_chu}Extracted Account --> {green}{uid}.')
                                print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
                                success_count.append(uid)
            else:  # inserted
                print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
                print(f'     {red}[FAILED]: {violet_chu}TO EXTRACT Account --> {red}{uid}.')
                print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
            print(f'     [ERROR] Error extracting account: {uid}. Reason: {str(e)}\n')

def proz(accounts_file, token_output_path, extract_type):
    """Process the accounts and extract tokens concurrently."""  # inserted
    success_count = []
    existing_uids = set()
    if os.path.exists(token_output_path):
        with open(token_output_path, 'r') as f:
            existing_uids = {line.split('|')[0] for line in f.readlines()}
    try:
        with open(accounts_file, 'r') as file:
            pass  # postinserted
    except FileNotFoundError:
            accounts = file.readlines()
                accounts = [line.strip() for line in accounts if '|' in line.strip()]
                    if not accounts:
                        print(f'No valid accounts found in {accounts_file}.')
                        return
                    with thread.ThreadPoolExecutor(max_workers=30) as executor:
                        futures = [executor.submit(bgraph, uid, pw, token_output_path, extract_type, success_count, existing_uids) for uid, pw in [account.split('|') for account in accounts]]
                        for future in futures:
                            future.result()
                            print('───────────────────────────────────────────────────────────────')
    print(f'File not found: {accounts_file}')
    return None
    else:  # inserted
        pass  # postinserted
    pass
import requests
import random
import concurrent.futures as thread
import os
import string
fbav = f'{random.randint(111, 999)}.0.0.{random.randint(11, 99)}.{random.randint(111, 999)}'
fbbv = str(random.randint(111111111, 999999999))
fbrv = '0'
random_seed = random.Random()
adid = ''.join(random_seed.choices(string.hexdigits, k=16))
ua_bgraph = '[FBAN/FB4A;FBAV/' + str(random.randint(49, 66)) + '.0.0.' + str(random.randrange(20, 49)) + str(random.randint(11, 99)) + ';FBBV/' + str(random.randint(11111111, 77777777)) + ';' + '[FBAN/FB4A;FBAV/' + fbav + ';FBBV/' + fbbv + ';FBDM/{density=3.0,width=1080,height=2107};FBLC/fr_FR;FBRV/' + fbrv + ';FBCR/Ooredoo TN;FBMF/HUAWEI;FBBD/HUAWEI;FBPN/com.facebook.katana;FBDV/MAR-LX1M;FBSV/9;FBOP/1;FBCA/arm64-v8a:]'

def load_existing_tokens(path_file):
    """Load existing accounts or pages from the output file."""  # inserted
    return open(path_file, 'r') as f, {line.split('|')[0] for line in f.readlines()} if os.path.exists(path_file) else set()
        return set()
import hashlib
import requests

def get_token(username, password):
    url = 'https://api.facebook.com/restserver.php'
    ua = generate_random_ua()
    api_key = '882a8490361da98702bf97a021ddc14d'
    secret = '62f8ce9f74b12f84c123cc23437a4a32'
    sig_string = f'api_key={api_key}email={username}format=JSONlocale=vi_vnmethod=auth.loginpassword={password}return_ssl_resources=0v=1.0{secret}'
    sig = hashlib.md5(sig_string.encode('utf-8')).hexdigest()
    payload = {'api_key': api_key, 'email': username, 'format': 'JSON', 'locale': 'vi_vn', 'method': 'auth.login', 'password': password, 'return_ssl_resources': '0', 'v': '1.0', 'sig': sig}
    headers = {'user-agent': ua}
    try:
        response = requests.post(url, data=payload, headers=headers, verify=False)
        response.raise_for_status()
        data = response.json()
        return data.get('access_token', 'Access token not found.')
    except requests.RequestException as e:
        return f'Request failed: {e}'
    except ValueError:
        return 'Error parsing response.'
    else:  # inserted
        pass

def mama(uid, pw, path_file, extract_type, success_count, existing_tokens):
    token = get_token(uid, pw)
    if token == 'Access token not found.':
        print(f'{uid}  ─────> {red}FAILED TO EXTRACT TOKEN! ')
        return
    gene = generate_random_ua()
    if uid in existing_tokens:
        print('[1;37m───────────────────────────────────────────────────────────────[0m')
        print(f'     {white}ACCOUNT ─────> {red}{uid} {green}ALREADY EXISTS')
        return
    pages = extract_fb_pages(token)
    if pages:
        for page in pages:
            page_id = page['id']
            if page_id not in existing_tokens:
                with open(path_file, 'a') as f:
                    f.write(f"{page_id}|{page['accessToken']}\n")
                print(f'{white}{uid}  ─────> {green}Page ID: {red}{page_id} {yellow}EXTRACTED SUCCESSFULLY')
                existing_tokens.add(page_id)
            else:  # inserted
                print(f'{white}ID:  {page_id} ─────> {green}ALREADY EXISTS ! ')
    else:  # inserted
        print(f'{white}{uid} ─────> {red}DOESN\'T HAVE PAGES !')
    success_count.append(uid)
import requests
import random
import string
import os
CODE_FILE = '/sdcard/boostphere/generated_code.txt'

def ensure_file_exists():
    """Ensure that the code file exists by creating it if it doesn\'t exist."""  # inserted
    open(CODE_FILE, 'a').write('')

def generate_code():
    """Generate a unique code in the format BOOSTPHERE-XXX-XXXXX."""  # inserted
    prefix = 'BOOSTPHERE'
    number_part = ''.join(random.choices(string.digits, k=3))
    letters_part = ''.join(random.choices(string.ascii_uppercase + string.digits, k=5))
    return f'{prefix}-{number_part}-{letters_part}'

def save_code(code):
    """Save the generated code to a file."""  # inserted
    with open(CODE_FILE, 'w') as file:
        file.write(code.strip())

def load_code():
    """Load the code from the file, if it exists."""  # inserted
    if os.path.exists(CODE_FILE):
        with open(CODE_FILE, 'r') as file:
            return file.read().strip()

def is_code_approved(code):
    """Check if the generated code is approved by fetching the approval list."""  # inserted
    try:
        url = 'https://raw.githubusercontent.com/boostphere/Approval/main/Approval'
        response = requests.get(url)
        response.raise_for_status()
        approved_codes = [line.split('#')[0].strip().upper() for line in response.text.splitlines() if line.strip()!= ''] in code.strip().upper() in approved_codes
    except requests.RequestException as e:
        print(f'Error fetching the approval list: {e}')
        return False

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def banner():
    print('BOOSTPHERE TOOL v1.0')

def generate_and_check_code():
    ensure_file_exists()
    code = load_code()
    if not code:
        code = generate_code()
        save_code(code)
        clear_screen()
        banner()
        print(f'      [93mYOUR GENERATED CODE [0m: [91m{code}')
    else:  # inserted
        clear_screen()
        banner()
        print(f'      [93mYOUR CODE [0m: [91m{code}')
    if is_code_approved(code):
        main()
    else:  # inserted
        print('[91m───────────────────────────────────────────────────────────────[0m')
        print('[91mCODE IS NOT APPROVED![0m [93mPLEASE SEND IT TO[0m [97m: [93mhttps://www.facebook.com/profile.php?id=61575256934300')

def extract_fb_pages(token):
    url = 'https://graph.facebook.com/v18.0/me/accounts'
    headers = {'Authorization': f'Bearer {token}'}
    pages_data = []
    while url:
        response = requests.get(url, headers=headers)
        if response.status_code!= 200:
            print(f'Error: {response.text}')
            return
        data = response.json()
        for page in data.get('data', []):
            pages_data.append({'id': page.get('id'), 'accessToken': page.get('access_token')})
        url = data.get('paging', {}).get('next')
    return pages_data

def prozc(accounts_file, token_output_path, extract_type):
    success_count = []
    existing_tokens = load_existing_tokens(token_output_path)
    try:
        with open(accounts_file, 'r') as file:
            pass  # postinserted
    except FileNotFoundError:
            accounts = file.readlines()
                accounts = [line.strip() for line in accounts if '|' in line.strip()]
                    if not accounts:
                        print(f'No valid accounts found in {accounts_file}.')
                        return
                    with thread.ThreadPoolExecutor(max_workers=30) as executor:
                        futures = [executor.submit(mama, uid, pw, token_output_path, extract_type, success_count, existing_tokens) for uid, pw in [account.split('|') for account in accounts]]
                        for future in futures:
                            future.result()
                            print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
                            print(f'     [1;34m[SUCCESS][0m: {len(success_count)} {extract_type}(s) successfully extracted.')
                            print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
            print(f'File not found: {accounts_file}')
        else:  # inserted
            pass

def axl3():
    clear_screen()
    banner()
    folder_path = '/sdcard/boostphere'
    print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
    print('     [31m[01] [32mFRA EXTRACT ACCOUNT')
    print('     [31m[02] [32mFRA EXTRACT PAGES')
    print('     [31m[03] [32mRPW EXTRACT ACCOUNT')
    print('     [31m[04] [32mRPW EXTRACT PAGES')
    print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
    save_choice = input('     [32mCHOICE: ').strip()
    if save_choice == '1':
        account_file = os.path.join(folder_path, 'FRAACCOUNT.txt')
        extract_type = 'account'
    else:  # inserted
        if save_choice == '2':
            account_file = os.path.join(folder_path, 'FRAPAGES.txt')
            extract_type = 'page'
        else:  # inserted
            if save_choice == '3':
                account_file = os.path.join(folder_path, 'RPWACCOUNT.txt')
                extract_type = 'account'
            else:  # inserted
                if save_choice == '4':
                    account_file = os.path.join(folder_path, 'RPWPAGES.txt')
                    extract_type = 'page'
                else:  # inserted
                    print('Invalid choice. Exiting.')
                    return
    print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
    print('     [33mTHE FORMAT SHOULD BE [31muid|pass')
    print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
    file_path = input('     [33mPATH: ').strip()
    token_output_path = account_file
    prozc(file_path, token_output_path, extract_type)
import requests
import random
import concurrent.futures as thread
import os
import string
fbav = f'{random.randint(111, 999)}.0.0.{random.randint(11, 99)}.{random.randint(111, 999)}'
fbbv = str(random.randint(111111111, 999999999))
fbrv = '0'
random_seed = random.Random()
adid = ''.join(random_seed.choices(string.hexdigits, k=16))
ua_bgraph = '[FBAN/FB4A;FBAV/' + str(random.randint(49, 66)) + '.0.0.' + str(random.randrange(20, 49)) + str(random.randint(11, 99)) + ';FBBV/' + str(random.randint(11111111, 77777777)) + ';' + '[FBAN/FB4A;FBAV/' + fbav + ';FBBV/' + fbbv + ';FBDM/{density=3.0,width=1080,height=2107};FBLC/fr_FR;FBRV/' + fbrv + ';FBCR/Ooredoo TN;FBMF/HUAWEI;FBBD/HUAWEI;FBPN/com.facebook.katana;FBDV/MAR-LX1M;FBSV/9;FBOP/1;FBCA/arm64-v8a:]'

def load_existing_tokens(path_file):
    """Load existing accounts or pages from the output file."""  # inserted
    return open(path_file, 'r') as f, {line.split('|')[0] for line in f.readlines()} if os.path.exists(path_file) else set()
        return set()

def bgraph_page(uid, pw, path_file, extract_type, success_count, existing_tokens):
    accessToken = '350685531728|62f8ce9f74b12f84c123cc23437a4a32'
    gene = generate_random_ua()
    if uid in existing_tokens:
        print('[1;37m───────────────────────────────────────────────────────────────[0m')
        print(f'     {white}ACCOUNT ─────> {red}{uid} {green}ALREADY EXISTS')
        return
    data = {'method': 'auth.login', 'fb_api_req_friendly_name': 'authenticate', 'fb_api_caller_class': 'com.facebook.account.login.protocol.Fb4aAuthHandler', 'api_key': '62f8ce9f74b12f84c123cc23437a4a32', 'email': uid, 'password': pw, 'access_token': accessToken}
    header = {'User-Agent': gene, 'X-FB-Connection-Type': 'WIFI'}
    url = 'https://b-graph.facebook.com/auth/login?include_headers=false&decode_body_json=false&streamable_json_response=true'
    try:
        response = requests.post(url, data=data, header=header, allow_redirects=False).json()
        if 'access_token' in response:
            token = response['access_token']
            pages = extract_fb_pages(token)
            if pages:
                for page in pages:
                    page_id = page['id']
                    if page_id not in existing_tokens:
                        with open(path_file, 'a') as f:
                            pass  # postinserted
    except Exception as e:
                            f.write(f"{page_id}|{page['accessToken']}\n")
                                print(f'{white}{uid}  ─────> {green}Page ID: {red}{page_id} {yellow}EXTRACTED SUCCESSFULLY')
                                existing_tokens.add(page_id)
                    else:  # inserted
                        print(f'{white}ID:  {page_id} ─────> {green}ALREADY EXISTS ! ')
            else:  # inserted
                print(f'{white}{uid} ─────> {red}DOESN\'T HAVE PAGES !')
            success_count.append(uid)
        else:  # inserted
            print(f'{white}{uid}  ─────> {red}FAILED TO EXTRACT ! ')
            print(f'[ERROR] Error extracting account: {uid}. Reason: {str(e)}')
import requests
import random
import string
import os
CODE_FILE = '/sdcard/boostphere/generated_code.txt'

def ensure_file_exists():
    """Ensure that the code file exists by creating it if it doesn\'t exist."""  # inserted
    open(CODE_FILE, 'a').write('')

def generate_code():
    """Generate a unique code in the format BOOSTPHERE-XXX-XXXXX."""  # inserted
    prefix = 'BOOSTPHERE'
    number_part = ''.join(random.choices(string.digits, k=3))
    letters_part = ''.join(random.choices(string.ascii_uppercase + string.digits, k=5))
    return f'{prefix}-{number_part}-{letters_part}'

def save_code(code):
    """Save the generated code to a file."""  # inserted
    with open(CODE_FILE, 'w') as file:
        file.write(code.strip())

def load_code():
    """Load the code from the file, if it exists."""  # inserted
    if os.path.exists(CODE_FILE):
        with open(CODE_FILE, 'r') as file:
            return file.read().strip()

def is_code_approved(code):
    """Check if the generated code is approved by fetching the approval list."""  # inserted
    try:
        url = 'https://raw.githubusercontent.com/M0koli/approval/refs/heads/main/approval.txt'
        response = requests.get(url)
        response.raise_for_status()
        approved_codes = [line.split('#')[0].strip().upper() for line in response.text.splitlines() if line.strip()!= ''] in code.strip().upper() in approved_codes
    except requests.RequestException as e:
        print(f'Error fetching the approval list: {e}')
        return False

def clear_screen():
    os.system('cls' if os.name == 'nt' else 'clear')

def banner():
    print('BOOSTPHERE TOOL v1.0')

def generate_and_check_code():
    ensure_file_exists()
    code = load_code()
    if not code:
        code = generate_code()
        save_code(code)
        clear_screen()
        banner()
        print(f'      [93mYOUR GENERATED CODE [0m: [91m{code}')
    else:  # inserted
        clear_screen()
        banner()
        print(f'      [93mYOUR CODE [0m: [91m{code}')
    if is_code_approved(code):
        main()
    else:  # inserted
        print('[91m───────────────────────────────────────────────────────────────[0m')
        print('[91mCODE IS NOT APPROVED![0m [93mPLEASE SEND IT TO[0m [97m: [93mhttps://www.facebook.com/profile.php?id=61575256934300')

def extract_fb_pages(token):
    url = 'https://graph.facebook.com/v18.0/me/accounts'
    headers = {'Authorization': f'Bearer {token}'}
    pages_data = []
    while url:
        response = requests.get(url, headers=headers)
        if response.status_code!= 200:
            print(f'Error: {response.text}')
            return
        data = response.json()
        for page in data.get('data', []):
            pages_data.append({'id': page.get('id'), 'accessToken': page.get('access_token')})
        url = data.get('paging', {}).get('next')
    return pages_data

def prozc(accounts_file, token_output_path, extract_type):
    success_count = []
    existing_tokens = load_existing_tokens(token_output_path)
    try:
        with open(accounts_file, 'r') as file:
            pass  # postinserted
    except FileNotFoundError:
            accounts = file.readlines()
                accounts = [line.strip() for line in accounts if '|' in line.strip()]
                    if not accounts:
                        print(f'No valid accounts found in {accounts_file}.')
                        return
                    with thread.ThreadPoolExecutor(max_workers=30) as executor:
                        futures = [executor.submit(bgraph_page, uid, pw, token_output_path, extract_type, success_count, existing_tokens) for uid, pw in [account.split('|') for account in accounts]]
                        for future in futures:
                            future.result()
                            print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
                            print(f'     [1;34m[SUCCESS][0m: {len(success_count)} {extract_type}(s) successfully extracted.')
                            print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
            print(f'File not found: {accounts_file}')
        else:  # inserted
            pass

def axl1():
    clear_screen()
    banner()
    folder_path = '/sdcard/boostphere'
    print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
    print('     [31m[01] [32mFRA EXTRACT ACCOUNT')
    print('     [31m[02] [32mFRA EXTRACT PAGES')
    print('     [31m[03] [32mRPW EXTRACT ACCOUNT')
    print('     [31m[04] [32mRPW EXTRACT PAGES')
    print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
    save_choice = input('     [32mCHOICE: ').strip()
    if save_choice == '1':
        account_file = os.path.join(folder_path, 'FRAACCOUNT.txt')
        extract_type = 'account'
    else:  # inserted
        if save_choice == '2':
            account_file = os.path.join(folder_path, 'FRAPAGES.txt')
            extract_type = 'page'
        else:  # inserted
            if save_choice == '3':
                account_file = os.path.join(folder_path, 'RPWACCOUNT.txt')
                extract_type = 'account'
            else:  # inserted
                if save_choice == '4':
                    account_file = os.path.join(folder_path, 'RPWPAGES.txt')
                    extract_type = 'page'
                else:  # inserted
                    print('Invalid choice. Exiting.')
                    return
    print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
    print('     [33mTHE FORMAT SHOULD BE [31muid|pass')
    print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
    file_path = input('     [33mPATH: ').strip()
    token_output_path = account_file
    proz(file_path, token_output_path, extract_type)

def extraction():
    clear_screen()
    banner()
    print(f'{blue}[1] {violet_chu}EXTRACT {red}ACCOUNT')
    print(f'{blue}[2] {violet_chu}EXTRACT {red}PAGES')
    print(f'{blue}[3] {violet_chu}EXTRACT {red}ACCOUNT V2')
    print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
    choice = input(f'     {green}CHOICE: ').strip()
    if choice == '1':
        axl1()
    else:  # inserted
        if choice == '2':
            axl2()
        else:  # inserted
            if choice == '3':
                axl3()
            else:  # inserted
                print(f'     {red}INVALID CHOICE')

def axl2():
    clear_screen()
    banner()
    folder_path = '/sdcard/boostphere'
    print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
    print('     [31m[01] [32mFRA EXTRACT ACCOUNT')
    print('     [31m[02] [32mFRA EXTRACT PAGES')
    print('     [31m[03] [32mRPW EXTRACT ACCOUNT')
    print('     [31m[04] [32mRPW EXTRACT PAGES')
    print('    [34m───────────────────────────────────────────────────────────────[0m')
    save_choice = input('     [32mCHOICE: ').strip()
    if save_choice == '1':
        account_file = os.path.join(folder_path, 'FRAACCOUNT.txt')
        extract_type = 'account'
    else:  # inserted
        if save_choice == '2':
            account_file = os.path.join(folder_path, 'FRAPAGES.txt')
            extract_type = 'page'
        else:  # inserted
            if save_choice == '3':
                account_file = os.path.join(folder_path, 'RPWACCOUNT.txt')
                extract_type = 'account'
            else:  # inserted
                if save_choice == '4':
                    account_file = os.path.join(folder_path, 'RPWPAGES.txt')
                    extract_type = 'page'
                else:  # inserted
                    print('Invalid choice. Exiting.')
                    return
    print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
    print('     [33mTHE FORMAT SHOULD BE [31muid|pass')
    print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
    file_path = input('     [33mPATH: ').strip()
    prozc(file_path, account_file, extract_type)
folder_name = '/sdcard/boostphere'
file_names = ['FRAACCOUNT.txt', 'FRAPAGES.txt', 'RPWACCOUNT.txt', 'RPWPAGES.txt', 'generated_code.txt']
if not os.path.exists(folder_name):
    try:
        os.makedirs(folder_name)
    except Exception:
        pass  # postinserted
    else:  # inserted
        for file_name in file_names:
            file_path = os.path.join(folder_name, file_name)
            if os.path.exists(file_path):
                continue
            try:
                with open(file_path, 'w') as file:
                    pass  # postinserted
            except Exception:
                    pass
import requests
from concurrent.futures import ThreadPoolExecutor, as_completed

def perform_reaction(token, uid_url, reaction_type):
    """Send a reaction using the provided access token."""  # inserted
    access_token = token.split('|')[1]
    gene = generate_random_ua()
    auto_react = f'https://graph.facebook.com/{uid_url}/reactions?type={reaction_type}&method=post&access_token={access_token}'
    headers_ = {'User-Agent': gene, 'X-FB-Connection-Type': 'WIFI'}
    try:
        response = requests.post(auto_react, headers_=headers_)
        return (access_token, response.status_code, response.text)
    except requests.exceptions.RequestException as e:
        return (access_token, None, str(e))
from concurrent.futures import ThreadPoolExecutor
import re
import requests

def extract_user_id_prof(url):
    """Extract user ID from a Facebook profile URL."""  # inserted
    pattern = 'id=(\\d+)|profile\\.php\\?id=(\\d+)'
    match = re.search(pattern, url)
    if match:
        return match.group(1) or match.group(2)

def follow_account(page_access_token, account_id):
    gene = generate_random_ua()
    headers_ = {'User-Agent': gene, 'X-FB-Connection-Type': 'WIFI'}
    headers = {'Authorization': f'Bearer {page_access_token}', **headers_}
    try:
        response = requests.post(f'https://graph.facebook.com/v18.0/{account_id}/subscribers&method=post', headers=headers)
        return response.status_code == 200
    except requests.exceptions.RequestException as e:
        print(f'Request failed for token {page_access_token}: {e}')
        return False
    else:  # inserted
        pass

def auto_follow_fast():
    """Automatically follow a target account using tokens and pages."""  # inserted
    file_options = {1: '/sdcard/boostphere/FRAACCOUNT.txt', 2: '/sdcard/boostphere/FRAPAGES.txt', 3: '/sdcard/boostphere/RPWACCOUNT.txt', 4: '/sdcard/boostphere/RPWPAGES.txt'}
    clear_screen()
    banner()
    print(f'     {white}CHOOSE TYPE OF REACTORS: \n     {blue}[1] {green}FRA ACCOUNT \n     {blue}[2] {green}FRA PAGES\n     {blue}[3] {green}RPW ACCOUNT\n     {blue}[4] {green}RPW PAGES\n     {red}[0]  {red} EXIT \n    {blue}───────────────────────────────────────────────────────────────[0m')
    file_choice = int(input(f'    {green}Choose the type of followers : '))
    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
    file_path = file_options.get(file_choice)
    if not file_path:
        print('Invalid choice.')
        return
    try:
        with open(file_path, 'r') as file:
            pass  # postinserted
    except FileNotFoundError:
            tokens = [line.strip() for line in file.readlines() if line.strip()]
            else:  # inserted
                if len(tokens) == 0:
                    print('No tokens found in the selected file.')
                    return
                start_line = int(input(f'    {yellow}Enter the starting line (1 to {len(tokens)}): '))
                print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                tokens = tokens[start_line - 1:]
                account_id = extract_user_id_prof(input(f'   {yellow}Enter the target account URL: '))
                print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                if not account_id:
                    print('Invalid account ID.')
                    return
                try:
                    follow_limit = int(input(f'    {red}LIMIT: '))
                    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
        except ValueError:
                else:  # inserted
                    follow_count = 0
                    failed_count = 0
                    current_index = 0
                    with ThreadPoolExecutor(max_workers=20) as executor:
                        while follow_count < follow_limit and current_index < len(tokens):
                            token = tokens[current_index]
                            page_access_token = token.split('|')[1]
                            uid = token.split('|')[0]
                            future = executor.submit(follow_account, page_access_token, account_id)
                            success = future.result()
                            if success:
                                follow_count += 1
                                print('   {blue}───────────────────────────────────────────────────────────────[0m')
                                print(f'     {green}[REACTOR] {yellow}{uid}  {blue}───────> {green}SUCCESSFULLY FOLLOWED!')
                            else:  # inserted
                                failed_count += 1
                                print('   {blue}───────────────────────────────────────────────────────────────[0m')
                                print(f'   {red}[REACTOR] {yellow}{uid}  {blue}───────> {red}FAILED TO FOLLOW!')
                            current_index += 1
                                pass
                                current_index = 0
            print('File not found.')
            return
            print('Invalid number for follow limit.')
            return

def comment_with_token(post_id, comment, token):
    gene = generate_random_ua()
    if not token.startswith(('EA', 'EAA')) and '|' not in token:
        return f'Invalid token format: {token}'
    access_token = token.split('|')[1] if '|' in token else token
    if not access_token.startswith(('EA', 'EAA')):
        return f'Invalid access token: {access_token}'
    try:
        auto_comment_url = f'https://graph.facebook.com/{post_id}/comments'
        params = {'message': comment, 'access_token': access_token}
        time.sleep(1)
        headers = {'User-Agent': gene}
        response = requests.post(auto_comment_url, params=params, headers=headers)
        if response.status_code == 200:
            return f'\n             {blue}───────────────────────────────────────────────────────────────[0m\n            {red}[REACTOR] {token[:10]}... {blue}───────> {green}SUCCESSFULLY COMMENTED!'
        return f'    \n            {blue}───────────────────────────────────────────────────────────────[0m \n            {red}[REACTOR] {token[:10]}... {blue}───────> {red}FAILED - {response.status_code} {response.text}'
    except requests.exceptions.RequestException as e:
        return f'Request failed: {str(e)}'

def load_tokens(file_path):
    """Load tokens from the specified file."""  # inserted
    try:
        with open(file_path, 'r') as file, [line.strip() for line in file.readlines() if line.strip()] as tokens:
            pass  # postinserted
    except FileNotFoundError:
            return tokens
            print('File not found.')
            return []
        except Exception as e:
            print(f'Error loading tokens: {e}')
            return []

def follow_page(uid, access_token):
    gene = generate_random_ua()
    pass
    follow_url = f'https://graph.facebook.com/v20.0/{uid}/subscribers'
    headers = {'Authorization': f'Bearer {access_token}', 'User-Agent': gene, 'X-FB-Connection-Type': 'WIFI'}
    follow_response = make_http_request('POST', follow_url, headers=headers)
    if follow_response and 'error' in follow_response:
        print(f"Error following page with UID {uid}: {follow_response['error']['message']}")
    else:  # inserted
        if follow_response:
            print(f'[1;32m[SUCCESSFULLY] FOLLOWED the page/profile with UID {uid}[0m')

def make_http_request(method, url, headers=None, data=None):
    """Make an HTTP request."""  # inserted
    try:
        if method.upper() == 'POST':
            response = requests.post(url, headers=headers, data=data)
        else:  # inserted
            if method.upper() == 'GET':
                response = requests.get(url, headers=headers)
            else:  # inserted
                print(f'Unsupported HTTP method: {method}')
                return
        if response.status_code == 200:
            return response.json()
    except Exception as e:
        pass  # postinserted
    else:  # inserted
        print(f'HTTP request failed with status code: {response.status_code}')
        return response.json()
            print(f'An error occurred during the HTTP request: {str(e)}')
            return

def followingpage():
    """Main function to manage the follow and like actions based on user input."""  # inserted
    file_options = {1: '/sdcard/boostphere/FRAACCOUNT.txt', 2: '/sdcard/boostphere/FRAPAGES.txt', 3: '/sdcard/boostphere/RPWACCOUNT.txt', 4: '/sdcard/boostphere/RPWPAGES.txt'}
    clear_screen()
    banner()
    print(f'     {white}CHOOSE TYPE OF REACTORS: \n     {blue}[1] {green}FRA ACCOUNT \n     {blue}[2] {green}FRA PAGES\n     {blue}[3] {green}RPW ACCOUNT\n     {blue}[4] {green}RPW PAGES\n     {red}[0]  {red} EXIT \n    {blue}───────────────────────────────────────────────────────────────[0m')
    try:
        file_choice = int(input(f'    {green}Choose:  '))
        print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
        if file_choice not in file_options:
            print('Invalid choice.')
            return
        file_path = file_options[file_choice]
    except ValueError:
        pass  # postinserted
    else:  # inserted
        pass  # postinserted
    tokens = load_tokens(file_path)
    total_tokens = len(tokens)
    if total_tokens == 0:
        print('No tokens available from the selected file.')
        return
    try:
        start_line = int(input(f'    {green}Enter the starting line {red}(1 to {total_tokens}{red}): '))
        print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
        if start_line < 1 or start_line > total_tokens:
            print(f'Please enter a valid line number between 1 and {total_tokens}.')
            return
    except ValueError:
        pass  # postinserted
    else:  # inserted
        pass  # postinserted
    tokens = tokens[start_line - 1:]
    uid = input(f'    {green}Enter the Page ID : ').strip()
    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
    if not uid.isdigit():
        print('Invalid UID. Please ensure you entered a correct numeric UID.')
        return
    try:
        num_actions = int(input(f'    {green}LIMIT {red}(not exceeding {total_tokens}): ').strip())
        print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
        if num_actions > total_tokens:
            print(f'It exceeds the limit of {total_tokens}.')
            return
    except ValueError:
        pass  # postinserted
    else:  # inserted
        pass  # postinserted
    action_count = 0
    tasks = []
    with ThreadPoolExecutor(max_workers=2) as executor:
        for token in tokens[:num_actions]:
            future = executor.submit(follow_page, uid, token.split('|')[1])
            tasks.append(future)
            action_count += 1
        for task in as_completed(tasks):
            y = token.split('|')[0]
            try:
                task.result()
    except Exception as e:
        pass  # postinserted
    print(f'     {red}ID {white}: {blue}{y} | {green}\nSUCCESSFULLY FOLLOWED PAGE | ID:', uid)
    print(f'Completed {action_count} requested actions.')
        print('Please enter a valid number.')
        return None
    else:  # inserted
        pass
        print('Please enter a valid number.')
        return None
    else:  # inserted
        pass
        print('Invalid input. Please enter a valid number for the actions.')
        return
        print(f'An error occurred during execution: {str(e)}')

def perform_comment_fast():
    """Perform comments based on user input for file choice, starting line, post link, and number of comments."""  # inserted
    file_options = {1: '/sdcard/boostphere/FRAACCOUNT.txt', 2: '/sdcard/boostphere/FRAPAGES.txt', 3: '/sdcard/boostphere/RPWACCOUNT.txt', 4: '/sdcard/boostphere/RPWPAGES.txt'}
    clear_screen()
    banner()
    print(f'     {white}CHOOSE TYPE OF REACTORS: \n     {yellow}[1] {green}FRA ACCOUNT \n     {yellow}[2] {green}FRA PAGES\n     {yellow}[3] {green}RPW ACCOUNT\n     {yellow}[4] {green}RPW PAGES\n     {red}[0] {red}EXIT \n    {blue}───────────────────────────────────────────────────────────────[0m')
    try:
        file_choice = int(input(f'     {green}Choose: '))
        print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
        if file_choice not in file_options:
            print('Invalid choice.')
            return
        file_path = file_options[file_choice]
    except ValueError:
        pass  # postinserted
    else:  # inserted
        pass  # postinserted
    try:
        with open(file_path, 'r') as file:
            pass  # postinserted
    except FileNotFoundError:
            tokens = [line.strip() for line in file.readlines() if line.strip()]
            else:  # inserted
                available_tokens = len(tokens)
                if available_tokens == 0:
                    print('No tokens available from the selected file.')
                    return
                try:
                    start_line = int(input(f'    {green}Enter the starting line {red}(1 to {available_tokens}): '))
                    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                    if start_line < 1 or start_line > available_tokens:
                        print(f'Please enter a valid line number between 1 and {available_tokens}.')
                        return
    except ValueError:
            else:  # inserted
                tokens = tokens[start_line - 1:]
                a = input(f'    {green}Enter the post ID: ')
                post_id = get_combined_data(a)
                print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                try:
                    num_comments = int(input(f'    {red}Enter the number of comments: '))
                    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                    if num_comments <= 0:
                        print('Number of comments must be greater than 0.')
                        return
                except ValueError:
                    pass  # postinserted
            else:  # inserted
                comments_list = []
                for i in range(num_comments):
                    comment = input(f'    {green}Enter comment {i + 1}: ')
                    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                    comments_list.append(comment)
                try:
                    num_accounts = int(input(f'   {green}Enter the number of accounts to use for commenting (1 to {len(tokens)}): '))
                    if num_accounts > len(tokens) or num_accounts <= 0 or num_accounts > num_comments:
                        print(f'Please enter a valid number between 1 and {min(len(tokens), num_comments)}.')
                        return
                except ValueError:
                    pass  # postinserted
            else:  # inserted
                results = []
                comments_count = 0
                max_workers = 2
                import random
                random.shuffle(comments_list)
                with ThreadPoolExecutor(max_workers=max_workers) as executor:
                    future_to_token = {}
                    for i, token in enumerate(tokens[:num_accounts]):
                        comment = comments_list[i % len(comments_list)]
                        future = executor.submit(comment_with_token, post_id, comment, token)
                        future_to_token[future] = token
                    for future in as_completed(future_to_token):
                        try:
                            result = future.result()
                            print(result)
                            if 'SUCCESSFULLY' in result:
                                comments_count += 1
                except Exception as e:
                    pass  # postinserted
                print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                print(f'Total comments made: {comments_count}')
                print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
        print('Please enter a valid number.')
        print('File not found.')
    except Exception as e:
        print(f'Error loading tokens: {e}')
        print('Please enter a valid number.')
        print('Please enter a valid number.')
        return
        print('Please enter a valid number.')
        return None
    else:  # inserted
        pass
        print(f'Error processing token: {e}')

def unfollow_account(page_access_token, account_id):
    gene = generate_random_ua()
    headers_ = {'User-Agent': gene, 'X-FB-Connection-Type': 'WIFI'}
    headers = {'Authorization': f'Bearer {page_access_token}', **headers_}
    try:
        response = requests.post(f'https://graph.facebook.com/{account_id}/subscribers?method=delete&access_token={page_access_token}', headers=headers)
        return response.status_code == 200
    except requests.exceptions.RequestException as e:
        print(f'Request failed for token {page_access_token}: {e}')
        return False

def auto_unfollow_fast():
    """Automatically follow a target account using tokens and pages."""  # inserted
    file_options = {1: '/sdcard/boostphere/FRAACCOUNT.txt', 2: '/sdcard/boostphere/FRAPAGES.txt', 3: '/sdcard/boostphere/RPWACCOUNT.txt', 4: '/sdcard/boostphere/RPWPAGES.txt'}
    clear_screen()
    banner()
    print(f'     {white}CHOOSE TYPE OF REACTORS: \n     {blue}[1] {green}FRA ACCOUNT \n     {blue}[2] {green}FRA PAGES\n     {blue}[3] {green}RPW ACCOUNT\n     {blue}[4] {green}RPW PAGES\n     {red}[0]  {red} EXIT \n    {blue}───────────────────────────────────────────────────────────────[0m')
    file_choice = int(input(f'    {green}Choose the type of followers : '))
    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
    file_path = file_options.get(file_choice)
    if not file_path:
        print('Invalid choice.')
        return
    try:
        with open(file_path, 'r') as file:
            pass  # postinserted
    except FileNotFoundError:
            tokens = [line.strip() for line in file.readlines() if line.strip()]
            else:  # inserted
                if len(tokens) == 0:
                    print('No tokens found in the selected file.')
                    return
                start_line = int(input(f'    {yellow}Enter the starting line (1 to {len(tokens)}): '))
                print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                tokens = tokens[start_line - 1:]
                account_id = extract_user_id_prof(input(f'   {yellow}Enter the target account URL: '))
                print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                if not account_id:
                    print('Invalid account ID.')
                    return
                try:
                    follow_limit = int(input(f'    {red}LIMIT: '))
                    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
        except ValueError:
                else:  # inserted
                    follow_count = 0
                    failed_count = 0
                    current_index = 0
                    with ThreadPoolExecutor(max_workers=20) as executor:
                        while follow_count < follow_limit and current_index < len(tokens):
                            token = tokens[current_index]
                            page_access_token = token.split('|')[1]
                            uid = token.split('|')[0]
                            future = executor.submit(unfollow_account, page_access_token, account_id)
                            success = future.result()
                            if success:
                                follow_count += 1
                                print('   {blue}───────────────────────────────────────────────────────────────[0m')
                                print(f'     {green}[REACTOR] {yellow}{uid}  {blue}───────> {green}SUCCESSFULLY UNFOLLOWED!')
                            else:  # inserted
                                failed_count += 1
                                print('   {blue}───────────────────────────────────────────────────────────────[0m')
                                print(f'   {red}[REACTOR] {yellow}{uid}  {blue}───────> {red}FAILED TO FOLLOW!')
                            current_index += 1
                            if current_index >= len(tokens) and follow_count < follow_limit:
                                pass
                                current_index = 0
                print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
            print('File not found.')
            return None
        else:  # inserted
            pass
            print('Invalid number for follow limit.')
            return

def perform_reaction_fast():
    """Perform reactions based on user input for file choice, starting line, post link, reaction type, and number of reactions."""  # inserted
    file_options = {1: '/sdcard/boostphere/FRAACCOUNT.txt', 2: '/sdcard/boostphere/FRAPAGES.txt', 3: '/sdcard/boostphere/RPWACCOUNT.txt', 4: '/sdcard/boostphere/RPWPAGES.txt'}
    clear_screen()
    banner()
    print(f'     {white}CHOOSE TYPE OF REACTORS: \n     {blue}[1] {green}FRA ACCOUNT \n     {blue}[2] {green}FRA PAGES\n     {blue}[3] {green}RPW ACCOUNT\n     {blue}[4] {green}RPW PAGES\n     {red}[0]  {red} EXIT \n    {violet_chu}───────────────────────────────────────────────────────────────[0m')
    try:
        file_choice = int(input(f'    {green}Choose:  '))
        print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
        if file_choice not in file_options:
            print('Invalid choice.')
            return
        file_path = file_options[file_choice]
    except ValueError:
        pass  # postinserted
    else:  # inserted
        pass  # postinserted
    try:
        with open(file_path, 'r') as file:
            pass  # postinserted
    except FileNotFoundError:
            tokens = [line.strip() for line in file.readlines() if line.strip()]
            else:  # inserted
                available_tokens = len(tokens)
                if available_tokens == 0:
                    print('No tokens available from the selected file.')
                    return
                try:
                    start_line = int(input(f'    {green}Enter the starting line {red}(1 to {available_tokens}{red}): '))
                    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                    if start_line < 1 or start_line > available_tokens:
                        print(f'Please enter a valid line number between 1 and {available_tokens}.')
                        return
    except ValueError:
            else:  # inserted
                tokens = tokens[start_line - 1:]
                print(f'    {violet_chu}───────────────────────────────────────────────────────────────[0m')
                z = input(f'   {green}Enter the post link or ID: ')
                post_id = get_combined_data(z)
                print(f'    {violet_chu}───────────────────────────────────────────────────────────────[0m')
                uid_url = post_id
                print('    '.join(f'{yellow}Choose the reaction type:\n     {blue}[1] {green}LIKE\n     {blue}[2] {green}LOVE\n     {blue}[3] {green}WOW\n     {blue}[4] {green}SAD\n     {blue}[5] {green}ANGRY\n     {blue}[6] {green}HAHA\n     {blue}[7] {green}CARE\n    {violet_chu}───────────────────────────────────────────────────────────────[0m'))
                try:
                    reaction_choice = int(input(f'     {green}Choose: '))
                    reaction_map = {1: 'LIKE', 2: 'LOVE', 3: 'WOW', 4: 'SAD', 5: 'ANGRY', 6: 'HAHA', 7: 'CARE'}
                    reaction_type = reaction_map.get(reaction_choice, None)
                    if reaction_type is None:
                        print('Invalid reaction choice.')
                        return
                except ValueError:
                    pass  # postinserted
            else:  # inserted
                print(f'    {violet_chu}───────────────────────────────────────────────────────────────[0m')
                try:
                    num_reactions = int(input(f'     {green}Enter the number of reactions: '))
                    print(f'    {violet_chu}───────────────────────────────────────────────────────────────[0m')
                except ValueError:
                    pass  # postinserted
                else:  # inserted
                    max_workers = 20
                    reactions_count = 0
                    total_successful_reactions = 0
                    results = []
                    tokens_used = 0
                    while total_successful_reactions < num_reactions and tokens_used < available_tokens:
                        remaining_tokens = tokens[tokens_used:]
                        tokens_batch = remaining_tokens[:num_reactions - total_successful_reactions]
                        with ThreadPoolExecutor(max_workers=max_workers) as executor:
                            future_to_token = {executor.submit(perform_reaction, token, uid_url, reaction_type): token for token in tokens_batch}
                            for future in as_completed(future_to_token):
                                token = future_to_token[future]
                                uid = token.split('|')[0]
                                try:
                                    access_token, status_code, response_text = future.result()
                                    if status_code == 200:
                                        reactions_count += 1
                                        total_successful_reactions += 1
                                        print(f'     {red}[REACTOR] {yellow}{uid}  {blue}───────> {green}SUCCESSFULLY REACTED!')
                                        print(f'    {violet_chu}───────────────────────────────────────────────────────────────[0m')
                                    else:  # inserted
                                        pass
                except Exception as e:
                        tokens_used += len(tokens_batch)
                        if tokens_used >= available_tokens:
                            print('No more tokens available.')
                            break
                print(f'{violet_chu}───────────────────────────────────────────────────────────────[0m')
                print(f'{red}TOTAL SUCCESSFUL REACTIONS: {green}{total_successful_reactions}')
        print('Please enter a valid number.')
        print('File not found.')
        return
    except Exception as e:
        print(f'Error loading tokens: {e}')
        print('Please enter a valid number.')
        print('Please enter a valid number.')
        print(f'    {violet_chu}───────────────────────────────────────────────────────────────[0m')
        print('Please enter a valid number for reactions.')
        print(f'Error processing token {token}: {e}')

def count_tokens(accounts_file, pages_file):
    """Count the number of accounts and pages stored in the respective files."""  # inserted
    total_accounts = 0
    total_pages = 0
    try:
        with open(accounts_file, 'r') as af:
            pass  # postinserted
    except FileNotFoundError:
            total_accounts = sum((1 for line in af if line.strip()))
            else:  # inserted
                try:
                    with open(pages_file, 'r') as pf:
                        pass  # postinserted
                except FileNotFoundError:
                        total_pages = sum((1 for line in pf if line.strip()))
                        else:  # inserted
                            return (total_accounts, total_pages)
            print(f'Account file not found: {accounts_file}')
        else:  # inserted
            pass
            print(f'Page file not found: {pages_file}')

def load_tokens(file_path):
    """Load tokens from the specified file."""  # inserted
    try:
        with open(file_path, 'r') as file, [line.strip() for line in file.readlines() if line.strip()] as tokens:
            pass  # postinserted
    except FileNotFoundError:
            return tokens
            print('File not found.')
            return []
        except Exception as e:
            print(f'Error loading tokens: {e}')
            return []

def unjoin_group(group_id, profile_id, access_token):
    """Attempt to join a group using the provided access token."""  # inserted
    gene = generate_random_ua()
    try:
        url = f'https://graph.facebook.com/{group_id}/members?method=delete'
        params = {'access_token': access_token, 'User-Agent': gene, 'member': profile_id}
        response = requests.post(url, params=params)
        if response.status_code == 200:
            return True
    except requests.exceptions.RequestException:
        pass  # postinserted
    else:  # inserted
        pass  # postinserted
    return False
        return False
    else:  # inserted
        pass

def get_profile_id(access_token):
    """Retrieve the profile ID using the provided access token."""  # inserted
    try:
        url = 'https://graph.facebook.com/me'
        params = {'access_token': access_token}
        response = requests.get(url, params=params)
        if response.status_code == 200:
            return response.json().get('id')
    except requests.exceptions.RequestException:
        pass  # postinserted
    else:  # inserted
        pass  # postinserted
    return None
        return None
    else:  # inserted
        pass

def unperform_group_join():
    """Perform group joins based on user input for file choice, group ID, and number of tokens."""  # inserted
    clear_screen()
    banner()
    file_options = {1: '/sdcard/boostphere/FRAACCOUNT.txt', 2: '/sdcard/boostphere/FRAPAGES.txt', 3: '/sdcard/boostphere/RPWACCOUNT.txt', 4: '/sdcard/boostphere/RPWPAGES.txt'}
    print('     [1;37mCHOOSE TYPE OF ACCOUNTS TO JOIN GROUP: \n     [1;34m[1] [1;32mFRA ACCOUNT \n     [1;34m[2] [1;32mFRA PAGES\n     [1;34m[3] [1;32mRPW ACCOUNT\n     [1;34m[4] [1;32mRPW PAGES\n     [1;31m[0] [1;31mEXIT \n    [1;34m───────────────────────────────────────────────────────────────[0m')
    try:
        file_choice = int(input('   [1;32mChoose: '))
        print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
        if file_choice not in file_options:
            print('Invalid choice.')
            return
        file_path = file_options[file_choice]
    except ValueError:
        pass  # postinserted
    else:  # inserted
        pass  # postinserted
    try:
        with open(file_path, 'r') as file:
            pass  # postinserted
    except FileNotFoundError:
            tokens = [line.strip() for line in file.readlines() if line.strip()]
            else:  # inserted
                available_tokens = len(tokens)
                if available_tokens == 0:
                    print('No tokens available from the selected file.')
                    return
                try:
                    start_line = int(input(f'   [1;32mEnter the starting line (1 to {available_tokens}): '))
                    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                    if start_line < 1 or start_line > available_tokens:
                        print(f'Please enter a valid line number between 1 and {available_tokens}.')
                        return
    except ValueError:
            else:  # inserted
                tokens = tokens[start_line - 1:]
                group_id = input(f'   {yellow}[1;32mEnter the group ID: ')
                print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                try:
                    num_tokens = int(input('   [1;32mEnter Limit: '))
                    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                except ValueError:
                    pass  # postinserted
                else:  # inserted
                    if num_tokens > len(tokens):
                        print(f'[1;31mERROR: Number exceeds available tokens ({len(tokens)}).')
                        print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                        return
                    join_count = 0
                    failed_count = 0
                    retries_left = num_tokens
                    max_workers = 2
                    results = []
                    with ThreadPoolExecutor(max_workers=max_workers) as executor:
                        future_to_token = {}
                        while join_count < num_tokens and retries_left > 0:
                            for token in tokens[:retries_left]:
                                access_token = token.split('|')[1]
                                profile_id = get_profile_id(access_token)
                                if profile_id:
                                    future = executor.submit(unjoin_group, group_id, profile_id, access_token)
                                    future_to_token[future] = token
                                else:  # inserted
                                    print(f'[1;31m[FAILED] [1;37mFailed to retrieve profile ID for token [1;33m{token}[0m')
                            for future in as_completed(future_to_token):
                                token = future_to_token[future]
                                try:
                                    success = future.result()
                                    if success:
                                        join_count += 1
                                        print(f'[1;32m[SUCCESS] [1;37mSuccessfully unjoined group {group_id}')
                                    else:  # inserted
                                        failed_count += 1
                                        print(f'{red}[UNSUCCESS] [1;FAILED unjoined group {group_id}')
                                    if join_count >= num_tokens:
                                        pass  # postinserted
                except Exception as e:
                                else:  # inserted
                                    break
                            retries_left = num_tokens - join_count
                        print('[1;34m───────────────────────────────────────────────────────────────[0m')
                        print(f'[1;32mTOTAL SUCCESSFUL: {join_count}[0m')
                        print(f'[1;31mTOTAL FAILED: {failed_count}[0m')
        print('Please enter a valid number.')
        print('File not found.')
        return
    except Exception as e:
        print(f'Error loading tokens: {e}')
        return
        print('Please enter a valid number.')
        return
        print('Please enter a valid number for tokens.')
        return None
    else:  # inserted
        pass
        print(f'Error processing token {token}: {e}')

def like_page(uid, access_token):
    """\n    Follow and like a Facebook page/profile using the given UID and access token.\n    """  # inserted
    gene = generate_random_ua()
    headers = {'Authorization': f'Bearer {access_token}', 'User-Agent': gene}
    like_url = f'https://graph.facebook.com/v20.0/{uid}/likes'
    like_response = make_http_request('POST', like_url, headers=headers)
    if like_response and 'error' in like_response:
        print(f"Error liking page with UID {uid}: {like_response['error']['message']}")
    else:  # inserted
        print(f'[1;32m[SUCCESSFULLY] LIKED the page/profile with UID {uid}[0m')

def make_http_request(method, url, headers=None, data=None):
    """Make an HTTP request."""  # inserted
    try:
        if method.upper() == 'POST':
            response = requests.post(url, headers=headers, data=data)
        else:  # inserted
            if method.upper() == 'GET':
                response = requests.get(url, headers=headers)
            else:  # inserted
                print(f'Unsupported HTTP method: {method}')
                return
        if response.status_code == 200:
            return response.json()
    except Exception as e:
        pass  # postinserted
    else:  # inserted
        print(f'HTTP request failed with status code: {response.status_code}')
        return response.json()
            print(f'An error occurred during the HTTP request: {str(e)}')
            return
import requests
import sys
import time
from concurrent.futures import ThreadPoolExecutor
gome_token = []

def tokz(input_cookies):
    for cookie in input_cookies:
        header_ = {'authority': 'business.facebook.com', 'accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9', 'accept-language': 'vi-VN,vi;q=0.9,fr-FR;q=0.8,fr;q=0.7,en-US;q=0.6,en;q=0.5', 'cache-control': 'max-age=0', 'cookie': cookie, 'referer': 'https://www.facebook.com/', 'sec-ch-ua': '\".Not/A)Brand\";v=\"99\", \"Google Chrome\";v=\"103\", \"Chromium\";v=\"103\"', 'sec-ch-ua-mobile': '?0', 'sec-ch-ua-platform': '\"Linux\"', 'sec-fetch-dest': 'document', 'sec-fetch-mode': 'navigate', 'sec-fetch-site': 'same-origin', 'sec-fetch-user': '?1', 'upgrade-insecure-requests': '1'}
        try:
            home_business = requests.get('https://business.facebook.com/content_management', headers=header_).text
            token = home_business.split('EAAG')[1].split('\",\"')[0]
            cookie_token = f'{cookie}|EAAG{token}'
            gome_token.append(cookie_token)
        except:
            pass
    else:  # inserted
        pass  # postinserted
    return gome_token

def share(tach, id_share):
    cookie = tach.split('|')[0]
    token = tach.split('|')[1]
    he = {'accept': '*/*', 'accept-encoding': 'gzip, deflate', 'connection': 'keep-alive', 'content-length': '0', 'cookie': cookie, 'host': 'graph.facebook.com'}
    try:
        requests.post(f'https://graph.facebook.com/me/feed?link=https://m.facebook.com/{id_share}&published=0&access_token={token}', headers=he).json()
    except:
        return

def shar():
    clear_screen()
    banner()
    input_cookies = input(f'     {green}Enter Cookie:  [38;2;233;233;233m').split(',')
    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
    id_share = input(f'     {green}Enter Post ID: [38;2;233;233;233m')
    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
    total_share = int(input(f'    {green}How Many Share: [38;2;233;233;233m'))
    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
    delay = int(input(f'    {green} Delay Share: [38;2;233;233;233m'))
    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
    print('[38;2;173;255;47m[*] [38;2;233;233;233mwaiting...', end='\r')
    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
    all = tokz(input_cookies)
    total_live = len(all)
    print(f'[38;2;173;255;47mLive: [38;2;233;233;233m{total_live} [38;2;173;255;47mCookies')
    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
    if total_live == 0:
        sys.exit()
    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
    stt = 0
    with ThreadPoolExecutor(max_workers=2000) as executor:
        futures = []
        while True:
            for tach in all:
                if stt >= total_share:
                    break
                futures.append(executor.submit(share, tach, id_share))
                stt += 1
                print(f'[38;2;173;255;47mShare: + [38;2;233;233;233m{stt}', end='\r')
                time.sleep(delay)
            if stt >= total_share:
                break
    gome_token.clear()
    input('[38;2;173;255;47m[*] [38;2;233;233;233mEnter^^[0m')

def join_group(group_id, profile_id, access_token):
    """Attempt to join a group using the provided access token."""  # inserted
    gene = generate_random_ua()
    try:
        url = f'https://graph.facebook.com/{group_id}/members/{profile_id}'
        params = {'access_token': access_token, 'X-FB-Connection-Type': 'WIFI', 'User-Agent': gene}
        response = requests.post(url, params=params)
        if response.status_code == 200:
            return True
    except requests.exceptions.RequestException:
        pass  # postinserted
    else:  # inserted
        pass  # postinserted
    return False
        return False
    else:  # inserted
        pass

def get_profile_id(access_token):
    """Retrieve the profile ID using the provided access token."""  # inserted
    try:
        url = 'https://graph.facebook.com/me'
        params = {'access_token': access_token}
        response = requests.get(url, params=params)
        if response.status_code == 200:
            return response.json().get('id')
    except requests.exceptions.RequestException:
        pass  # postinserted
    else:  # inserted
        pass  # postinserted
    return None
        return None
    else:  # inserted
        pass

def perform_group_join():
    """Perform group joins based on user input for file choice, group ID, and number of tokens."""  # inserted
    clear_screen()
    banner()
    file_options = {1: '/sdcard/boostphere/FRAACCOUNT.txt', 2: '/sdcard/boostphere/FRAPAGES.txt', 3: '/sdcard/boostphere/RPWACCOUNT.txt', 4: '/sdcard/boostphere/RPWPAGES.txt'}
    print('     [1;37mCHOOSE TYPE OF ACCOUNTS TO JOIN GROUP: \n     [1;34m[1] [1;32mFRA ACCOUNT \n     [1;34m[2] [1;32mFRA PAGES\n     [1;34m[3] [1;32mRPW ACCOUNT\n     [1;34m[4] [1;32mRPW PAGES\n     [1;31m[0] [1;31mEXIT \n    [1;34m───────────────────────────────────────────────────────────────[0m')
    try:
        file_choice = int(input('   [1;32mChoose: '))
        print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
        if file_choice not in file_options:
            print('Invalid choice.')
            return
        file_path = file_options[file_choice]
    except ValueError:
        pass  # postinserted
    else:  # inserted
        pass  # postinserted
    try:
        with open(file_path, 'r') as file:
            pass  # postinserted
    except FileNotFoundError:
            tokens = [line.strip() for line in file.readlines() if line.strip()]
            else:  # inserted
                available_tokens = len(tokens)
                if available_tokens == 0:
                    print('No tokens available from the selected file.')
                    return
                try:
                    start_line = int(input(f'   [1;32mEnter the starting line (1 to {available_tokens}): '))
                    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                    if start_line < 1 or start_line > available_tokens:
                        print(f'Please enter a valid line number between 1 and {available_tokens}.')
                        return
    except ValueError:
            else:  # inserted
                tokens = tokens[start_line - 1:]
                group_id = input(f'   {yellow}[1;32mEnter the group ID: ')
                print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                try:
                    num_tokens = int(input('   [1;32mEnter Limit: '))
                    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                except ValueError:
                    pass  # postinserted
                else:  # inserted
                    if num_tokens > len(tokens):
                        print(f'[1;31mERROR: Number exceeds available tokens ({len(tokens)}).')
                        print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                        return
                    join_count = 0
                    failed_count = 0
                    retries_left = num_tokens
                    max_workers = 2
                    results = []
                    with ThreadPoolExecutor(max_workers=max_workers) as executor:
                        future_to_token = {}
                        while join_count < num_tokens and retries_left > 0:
                            for token in tokens[:retries_left]:
                                access_token = token.split('|')[1]
                                profile_id = get_profile_id(access_token)
                                if profile_id:
                                    future = executor.submit(join_group, group_id, profile_id, access_token)
                                    future_to_token[future] = token
                                else:  # inserted
                                    print(f'[1;31m[FAILED] [1;37mFailed to retrieve profile ID for token [1;33m{token}[0m')
                            for future in as_completed(future_to_token):
                                token = future_to_token[future]
                                try:
                                    success = future.result()
                                    if success:
                                        join_count += 1
                                        print(f'[1;32m[SUCCESS] [1;37mSuccessfully joined group {group_id}')
                                    else:  # inserted
                                        failed_count += 1
                                        print(f'{red}[UNSUCCESS] [1;FAILED joined group {group_id}')
                                    if join_count >= num_tokens:
                                        pass  # postinserted
                except Exception as e:
                                else:  # inserted
                                    break
                            retries_left = num_tokens - join_count
                        print('[1;34m───────────────────────────────────────────────────────────────[0m')
                        print(f'[1;32mTOTAL SUCCESSFUL: {join_count}[0m')
                        print(f'[1;31mTOTAL FAILED: {failed_count}[0m')
        print('Please enter a valid number.')
        print('File not found.')
        return
    except Exception as e:
        print(f'Error loading tokens: {e}')
        return
        print('Please enter a valid number.')
        return
        print('Please enter a valid number for tokens.')
        return None
    else:  # inserted
        pass
        print(f'Error processing token {token}: {e}')

def LikingPage():
    """Main function to manage the follow and like actions based on user input."""  # inserted
    file_options = {1: '/sdcard/boostphere/FRAACCOUNT.txt', 2: '/sdcard/boostphere/FRAPAGES.txt', 3: '/sdcard/boostphere/RPWACCOUNT.txt', 4: '/sdcard/boostphere/RPWPAGES.txt'}
    clear_screen()
    banner()
    print(f'     {white}CHOOSE TYPE OF REACTORS: \n     {blue}[1] {green}FRA ACCOUNT \n     {blue}[2] {green}FRA PAGES\n     {blue}[3] {green}RPW ACCOUNT\n     {blue}[4] {green}RPW PAGES\n     {red}[0]  {red} EXIT \n    {blue}───────────────────────────────────────────────────────────────[0m')
    try:
        file_choice = int(input(f'    {green}Choose:  '))
        print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
        if file_choice not in file_options:
            print('Invalid choice.')
            return
        file_path = file_options[file_choice]
    except ValueError:
        pass  # postinserted
    else:  # inserted
        pass  # postinserted
    tokens = load_tokens(file_path)
    total_tokens = len(tokens)
    if total_tokens == 0:
        print('No tokens available from the selected file.')
        return
    try:
        start_line = int(input(f'    {green}Enter the starting line {red}(1 to {total_tokens}{red}): '))
        print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
        if start_line < 1 or start_line > total_tokens:
            print(f'Please enter a valid line number between 1 and {total_tokens}.')
            return
    except ValueError:
        pass  # postinserted
    else:  # inserted
        pass  # postinserted
    tokens = tokens[start_line - 1:]
    uid = input(f'    {green}Enter the Page/Profile UID: ').strip()
    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
    if not uid.isdigit():
        print('Invalid UID. Please ensure you entered a correct numeric UID.')
        return
    try:
        num_actions = int(input(f'    {green}LIMIT {red}(not exceeding {total_tokens}): ').strip())
        print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
        if num_actions > total_tokens:
            print(f'It exceeds the limit of {total_tokens}.')
            return
    except ValueError:
        pass  # postinserted
    else:  # inserted
        pass  # postinserted
    action_count = 0
    tasks = []
    with ThreadPoolExecutor(max_workers=2) as executor:
        for token in tokens[:num_actions]:
            future = executor.submit(like_page, uid, token.split('|')[1])
            tasks.append(future)
            action_count += 1
        for task in as_completed(tasks):
            y = token.split('|')[0]
            try:
                task.result()
    except Exception as e:
        pass  # postinserted
    print(f'     {red}ID {white}: {blue}{y} | {green}\nSUCCESSFULLY  LIKED  PAGE | ID:', uid)
    print(f'Completed {action_count} requested actions.')
        print('Please enter a valid number.')
        return None
    else:  # inserted
        pass
        print('Please enter a valid number.')
        return None
    else:  # inserted
        pass
        print('Invalid input. Please enter a valid number for the actions.')
        return
        print(f'An error occurred during execution: {str(e)}')

def load_tokens(file_path):
    """Load tokens from the specified file."""  # inserted
    try:
        with open(file_path, 'r') as file, [line.strip() for line in file.readlines() if line.strip()] as tokens:
            pass  # postinserted
    except FileNotFoundError:
            return tokens
            print('File not found.')
            return []
        except Exception as e:
            print(f'Error loading tokens: {e}')
            return []

def unfollow_page(uid, access_token):
    gene = generate_random_ua()
    pass
    follow_url = f'https://graph.facebook.com/v20.0/{uid}/subscribers?method=delete'
    headers = {'Authorization': f'Bearer {access_token}', 'User-Agent': gene}
    import requests
    response = requests.post(follow_url, headers=headers)
    if response.status_code == 200:
        print(f'{green} SUCCESSFULLY UNFOLLOW PAGE | {yellow}ID: {red}{uid}')
    else:  # inserted
        print(f'{red} FAILED TO UNFOLLOW PAGE | {yellow}ID: {red}{uid} ')

def unreact_comment(token, uid_url, reaction_type, reactions_count):
    gene = generate_random_ua()
    pass
    access_token = token.split('|')[1]
    url = f'https://graph.facebook.com/v18.0/{uid_url}/reactions?method=delete'
    params = {'access_token': access_token, 'type': reaction_type}
    headers_ = {'User-Agent': gene}
    try:
        response = requests.post(url, params=params, headers=headers_)
        return (access_token, response.status_code, response.text)
    except requests.exceptions.RequestException as e:
        return (access_token, None, str(e))
    else:  # inserted
        pass

def uncomment_react():
    """Perform reactions based on user input for file choice, starting line, post link, reaction type, and number of reactions."""  # inserted
    file_options = {1: '/sdcard/boostphere/FRAACCOUNT.txt', 2: '/sdcard/boostphere/FRAPAGES.txt', 3: '/sdcard/boostphere/RPWACCOUNT.txt', 4: '/sdcard/boostphere/RPWPAGES.txt'}
    clear_screen()
    banner()
    print(f'     {white}CHOOSE TYPE OF REACTORS: \n     {blue}[1] {green}FRA ACCOUNT \n     {blue}[2] {green}FRA PAGES\n     {blue}[3] {green}RPW ACCOUNT\n     {blue}[4] {green}RPW PAGES\n     {red}[0]  {red} EXIT \n    {blue}───────────────────────────────────────────────────────────────[0m')
    try:
        file_choice = int(input(f'    {green}Choose:  '))
        print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
        if file_choice not in file_options:
            print('Invalid choice.')
            return
        file_path = file_options[file_choice]
    except ValueError:
        pass  # postinserted
    else:  # inserted
        pass  # postinserted
    try:
        with open(file_path, 'r') as file:
            pass  # postinserted
    except FileNotFoundError:
            tokens = [line.strip() for line in file.readlines() if line.strip()]
            else:  # inserted
                available_tokens = len(tokens)
                if available_tokens == 0:
                    print('No tokens available from the selected file.')
                    return
                try:
                    start_line = int(input(f'    {green}Enter the starting line {red}(1 to {available_tokens}{red}): '))
                    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                    if start_line < 1 or start_line > available_tokens:
                        print(f'Please enter a valid line number between 1 and {available_tokens}.')
                        return
    except ValueError:
            else:  # inserted
                tokens = tokens[start_line - 1:]
                print(f'    {green}FORMAT {yellow}: {red}NULL')
                print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                post_id = input(f'   {green}POST ID: ')
                print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                comment_id = input(f'   {green}COMMENT ID: ')
                uid_url = f'{post_id}_{comment_id}'
                print(f'    {yellow}Choose the reaction type:\n     {blue}[1] {green}LIKE\n     {blue}[2] {green}LOVE\n     {blue}[3] {green}WOW\n     {blue}[4] {green}SAD\n     {blue}[5] {green}ANGRY\n     {blue}[6] {green}HAHA\n    {blue}───────────────────────────────────────────────────────────────[0m')
                try:
                    reaction_choice = int(input(f'     {green}Choose: '))
                    reaction_map = {1: 'LIKE', 2: 'LOVE', 3: 'WOW', 4: 'SAD', 5: 'ANGRY', 6: 'HAHA'}
                    reaction_type = reaction_map.get(reaction_choice, None)
                    if reaction_type is None:
                        print('Invalid reaction choice.')
                        return
                except ValueError:
                    pass  # postinserted
            else:  # inserted
                print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                try:
                    num_reactions = int(input(f'     {yellow}Enter the number of reactions: '))
                    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                except ValueError, print(f'    {blue}───────────────────────────────────────────────────────────────[0m'):
                    pass  # postinserted
                else:  # inserted
                    if num_reactions > len(tokens):
                        print(f'{red}ENTER AGAIN NOT exceeding {len(tokens)}')
                        print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                        return
                    reactions_count = 0
                    failed_reactions = 0
                    target_reactions = num_reactions
                    remaining_tokens = tokens[:num_reactions]
                    max_workers = 20
                    results = []
                    while reactions_count < target_reactions and remaining_tokens:
                        with ThreadPoolExecutor(max_workers=max_workers) as executor:
                            future_to_token = {executor.submit(unreact_comment, token, uid_url, reaction_type, reactions_count): token for token in remaining_tokens}
                            for future in as_completed(future_to_token):
                                token = future_to_token[future]
                                uid = token.split('|')[0]
                                try:
                                    access_token, status_code, response_text = future.result()
                                    if status_code == 200:
                                        reactions_count += 1
                                        print(f'     {red}[REACTOR] {yellow}{uid}  {blue}───────> {green}SUCCESSFULLY UNREACTED TO COMMENT!')
                                        print(f'{blue}───────────────────────────────────────────────────────────────[0m')
                                    else:  # inserted
                                        failed_reactions += 1
                                        pass
                except Exception as e:
                        remaining_tokens = [token for token in remaining_tokens if token not in future_to_token]
                        if failed_reactions > 0:
                            print(f'{red}Retrying failed reactions...{blue}')
        print('File not found.')
    except Exception as e:
        print(f'Error loading tokens: {e}')
        print('Please enter a valid number.')
        print('Please enter a valid number.')
        print('Please enter a valid number for reactions.')
        print(f'Error processing token {token}: {e}')

def react_comment(token, uid_url, reaction_type, reactions_count):
    gene = generate_random_ua()
    pass
    access_token = token.split('|')[1]
    url = f'https://graph.facebook.com/v18.0/{uid_url}/reactions?method=POST'
    params = {'access_token': access_token, 'type': reaction_type}
    headers_ = {'User-Agent': gene}
    try:
        response = requests.post(url, params=params, headers=headers_)
        return (access_token, response.status_code, response.text)
    except requests.exceptions.RequestException as e:
        return (access_token, None, str(e))
    else:  # inserted
        pass
import random
import requests
import time
from concurrent.futures import ThreadPoolExecutor, as_completed

def rep(post_id, comment, access_token):
    gene = generate_random_ua()
    pass
    if '|' in access_token:
        _, access_token = access_token.split('|', 1)
    if not access_token.startswith(('EA', 'EAA')):
        return f'Invalid token: {access_token}'
    try:
        converted_link = post_id
        auto_comment_url = f'https://graph.facebook.com/v13.0/{converted_link}/comments'
        params = {'message': comment, 'access_token': access_token}
        time.sleep(1)
        headers = {'user-agent': gene, 'X-FB-Connection-Type': 'WIFI'}
        response = requests.post(auto_comment_url, params=params, headers=headers)
        if response.status_code == 200:
            return f'[1;31m[SUCCESS][1;31m [1;32mSUCCESSFULLY COMMENTED: {green}{comment}[1;32m'
        return f'[1;31m[FAILED][1;31m FAILED TO COMMENT: {green}{comment} '
    except requests.exceptions.RequestException as e:
        return f'Request failed: {str(e)}'

def reply():
    """Perform comments based on user input for file choice, starting line, post link, and number of comments."""  # inserted
    file_options = {1: '/sdcard/boostphere/FRAACCOUNT.txt', 2: '/sdcard/boostphere/FRAPAGES.txt', 3: '/sdcard/boostphere/RPWACCOUNT.txt', 4: '/sdcard/boostphere/RPWPAGES.txt'}
    clear_screen()
    banner()
    print(f'     {white}CHOOSE TYPE OF REACTORS: \n     {yellow}[1] {green}FRA ACCOUNT \n     {yellow}[2] {green}FRA PAGES\n     {yellow}[3] {green}RPW ACCOUNT\n     {yellow}[4] {green}RPW PAGES\n     {red}[0] {red}EXIT \n    {blue}───────────────────────────────────────────────────────────────[0m')
    try:
        file_choice = int(input(f'     {green}Choose: '))
        print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
        if file_choice not in file_options:
            print('Invalid choice.')
            return
        file_path = file_options[file_choice]
    except ValueError:
        pass  # postinserted
    else:  # inserted
        pass  # postinserted
    try:
        with open(file_path, 'r') as file:
            pass  # postinserted
    except FileNotFoundError:
            tokens = [line.strip() for line in file.readlines() if line.strip()]
            else:  # inserted
                available_tokens = len(tokens)
                if available_tokens == 0:
                    print('No tokens available from the selected file.')
                    return
                try:
                    start_line = int(input(f'    {green}Enter the starting line {red}(1 to {available_tokens}): '))
                    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                    if start_line < 1 or start_line > available_tokens:
                        print(f'Please enter a valid line number between 1 and {available_tokens}.')
                        return
    except ValueError:
            else:  # inserted
                tokens = tokens[start_line - 1:]
                a = input(f'    {green}Enter the post ID: ')
                b = input(f'    {green}Enter the comment ID: ')
                result = f'{a}_{b}'
                post_id = result
                print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                try:
                    num_comments = int(input(f'    {red}Enter the number of comments: '))
                    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                    if num_comments <= 0:
                        print('Number of comments must be greater than 0.')
                        return
                except ValueError:
                    pass  # postinserted
            else:  # inserted
                comments_list = []
                for i in range(num_comments):
                    comment = input(f'    {green}Enter comment {i + 1}: ')
                    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                    comments_list.append(comment)
                try:
                    num_accounts = int(input(f'   {green}Enter the number of accounts to use for commenting (1 to {len(tokens)}): '))
                    if num_accounts > len(tokens) or num_accounts <= 0:
                        print(f'Please enter a valid number between 1 and {len(tokens)}.')
                        return
                except ValueError:
                    pass  # postinserted
            else:  # inserted
                results = []
                comments_count = 0
                max_workers = 2
                with ThreadPoolExecutor(max_workers=max_workers) as executor:
                    future_to_token = {}
                    for i, token in enumerate(tokens[:num_accounts]):
                        comment = random.choice(comments_list)
                        future = executor.submit(rep, post_id, comment, token)
                        future_to_token[future] = token
                    for future in as_completed(future_to_token):
                        try:
                            result = future.result()
                            print(result)
                            if 'SUCCESSFULLY' in result:
                                comments_count += 1
                except Exception as e:
                    pass  # postinserted
                print(f'Total comments made: {comments_count}')
        print('Please enter a valid number.')
        return
        print('File not found.')
    except Exception as e:
        print(f'Error loading tokens: {e}')
        print('Please enter a valid number.')
        print('Please enter a valid number.')
        print('Please enter a valid number.')
        return
        print(f'Error processing token: {e}')

def comment_react():
    """Perform reactions based on user input for file choice, starting line, post link, reaction type, and number of reactions."""  # inserted
    file_options = {1: '/sdcard/boostphere/FRAACCOUNT.txt', 2: '/sdcard/boostphere/FRAPAGES.txt', 3: '/sdcard/boostphere/RPWACCOUNT.txt', 4: '/sdcard/boostphere/RPWPAGES.txt'}
    clear_screen()
    banner()
    print(f'     {white}CHOOSE TYPE OF REACTORS: \n     {blue}[1] {green}FRA ACCOUNT \n     {blue}[2] {green}FRA PAGES\n     {blue}[3] {green}RPW ACCOUNT\n     {blue}[4] {green}RPW PAGES\n     {red}[0]  {red} EXIT \n    {blue}───────────────────────────────────────────────────────────────[0m')
    try:
        file_choice = int(input(f'    {green}Choose:  '))
        print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
        if file_choice not in file_options:
            print('Invalid choice.')
            return
        file_path = file_options[file_choice]
    except ValueError:
        pass  # postinserted
    else:  # inserted
        pass  # postinserted
    try:
        with open(file_path, 'r') as file:
            pass  # postinserted
    except FileNotFoundError:
            tokens = [line.strip() for line in file.readlines() if line.strip()]
            else:  # inserted
                available_tokens = len(tokens)
                if available_tokens == 0:
                    print('No tokens available from the selected file.')
                    return
                try:
                    start_line = int(input(f'    {green}Enter the starting line {red}(1 to {available_tokens}{red}): '))
                    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                    if start_line < 1 or start_line > available_tokens:
                        print(f'Please enter a valid line number between 1 and {available_tokens}.')
                        return
    except ValueError:
            else:  # inserted
                tokens = tokens[start_line - 1:]
                print(f'    {green}FORMAT {yellow}: {red}NULL')
                print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                post_id = input(f'   {green}POST ID: ')
                print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                comment_id = input(f'   {green}COMMENT ID: ')
                uid_url = f'{post_id}_{comment_id}'
                print('    '.join(f'{yellow}Choose the reaction type:\n     {blue}[1] {green}LIKE\n     {blue}[2] {green}LOVE\n     {blue}[3] {green}WOW\n     {blue}[4] {green}SAD\n     {blue}[5] {green}ANGRY\n     {blue}[6] {green}HAHA\n     {blue}[7] {green}CARE\n    {blue}───────────────────────────────────────────────────────────────[0m'))
                try:
                    reaction_choice = int(input(f'     {green}Choose: '))
                    reaction_map = {1: 'LIKE', 2: 'LOVE', 3: 'WOW', 4: 'SAD', 5: 'ANGRY', 6: 'HAHA', 7: 'CARE'}
                    reaction_type = reaction_map.get(reaction_choice, None)
                    if reaction_type is None:
                        print('Invalid reaction choice.')
                        return
                except ValueError:
                    pass  # postinserted
            else:  # inserted
                print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                try:
                    num_reactions = int(input(f'     {yellow}Enter the number of reactions: '))
                    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                except ValueError:
                    pass  # postinserted
                else:  # inserted
                    if num_reactions > len(tokens):
                        print(f'{red}ENTER AGAIN NOT exceeding {len(tokens)}')
                        print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                        return
                    reactions_count = 0
                    failed_reactions = 0
                    target_reactions = num_reactions
                    remaining_tokens = tokens[:num_reactions]
                    max_workers = 20
                    results = []
                    while reactions_count < target_reactions and remaining_tokens:
                        with ThreadPoolExecutor(max_workers=max_workers) as executor:
                            future_to_token = {executor.submit(react_comment, token, uid_url, reaction_type, reactions_count): token for token in remaining_tokens}
                            for future in as_completed(future_to_token):
                                token = future_to_token[future]
                                uid = token.split('|')[0]
                                try:
                                    access_token, status_code, response_text = future.result()
                                    if status_code == 200:
                                        reactions_count += 1
                                        print(f'     {red}[REACTOR] {yellow}{uid}  {blue}───────> {green}SUCCESSFULLY REACTED TO COMMENT!')
                                        print(f'{blue}───────────────────────────────────────────────────────────────[0m')
                                    else:  # inserted
                                        failed_reactions += 1
                                        pass
                except Exception as e:
                        remaining_tokens = [token for token in remaining_tokens if token not in future_to_token]
                        if failed_reactions > 0:
                            print(f'{red}Retrying failed reactions...{blue}')
                    print(f'{blue}───────────────────────────────────────────────────────────────[0m')
                    print(f'{green}TOTAL: {reactions_count} successfully reacted')
        print('Please enter a valid number.')
        print('File not found.')
        return
    except Exception as e:
        print(f'Error loading tokens: {e}')
        print('Please enter a valid number.')
        print('Please enter a valid number.')
        print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
        print('Please enter a valid number for reactions.')
        print(f'Error processing token {token}: {e}')

def unfollowingpage():
    """Main function to manage the follow and like actions based on user input."""  # inserted
    file_options = {1: '/sdcard/boostphere/FRAACCOUNT.txt', 2: '/sdcard/boostphere/FRAPAGES.txt', 3: '/sdcard/boostphere/RPWACCOUNT.txt', 4: '/sdcard/boostphere/RPWPAGES.txt'}
    clear_screen()
    banner()
    print(f'     {white}CHOOSE TYPE OF REACTORS: \n     {blue}[1] {green}FRA ACCOUNT \n     {blue}[2] {green}FRA PAGES\n     {blue}[3] {green}RPW ACCOUNT\n     {blue}[4] {green}RPW PAGES\n     {red}[0]  {red} EXIT \n    {blue}───────────────────────────────────────────────────────────────[0m')
    try:
        file_choice = int(input(f'    {green}Choose:  '))
        print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
        if file_choice not in file_options:
            print('Invalid choice.')
            return
        file_path = file_options[file_choice]
    except ValueError:
        pass  # postinserted
    else:  # inserted
        pass  # postinserted
    tokens = load_tokens(file_path)
    total_tokens = len(tokens)
    if total_tokens == 0:
        print('No tokens available from the selected file.')
        return
    try:
        start_line = int(input(f'    {green}Enter the starting line {red}(1 to {total_tokens}{red}): '))
        print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
        if start_line < 1 or start_line > total_tokens:
            print(f'Please enter a valid line number between 1 and {total_tokens}.')
            return
    except ValueError:
        pass  # postinserted
    else:  # inserted
        pass  # postinserted
    tokens = tokens[start_line - 1:]
    uid = input(f'    {green}Enter the Page/Profile UID: ').strip()
    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
    if not uid.isdigit():
        print('Invalid UID. Please ensure you entered a correct numeric UID.')
        return
    try:
        num_actions = int(input(f'    {green}LIMIT {red}(not exceeding {total_tokens}): ').strip())
        print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
        if num_actions > total_tokens:
            print(f'It exceeds the limit of {total_tokens}.')
            return
    except ValueError:
        pass  # postinserted
    else:  # inserted
        pass  # postinserted
    action_count = 0
    tasks = []
    with ThreadPoolExecutor(max_workers=2) as executor:
        for token in tokens[:num_actions]:
            future = executor.submit(unfollow_page, uid, token.split('|')[1])
            tasks.append(future)
            action_count += 1
        for task in as_completed(tasks):
            y = token.split('|')[0]
            try:
                task.result()
    except Exception as e:
        pass  # postinserted
    print(f'     {red}ID {white}: {blue}{y} | {green}\nSUCCESSFULLY UNFOLLOWED PAGE | ID:', uid)
    print(f'Completed {action_count} requested actions.')
        print('Please enter a valid number.')
        return None
    else:  # inserted
        pass
        print('Please enter a valid number.')
        return None
    else:  # inserted
        pass
        print('Invalid input. Please enter a valid number for the actions.')
        return
        print(f'An error occurred during execution: {str(e)}')

def banner():
    code = load_code()
    print(f'{dark_violet}\n      \n          \n            \n          \n                       \n                    \n     ██╗ ██████╗ ██╗   ██╗ █████╗ ███╗   ██╗    ██████╗ ███████╗ ██████╗ ██╗   ██╗██╗   ██╗ █████╗ \n     ██║██╔═══██╗██║   ██║██╔══██╗████╗  ██║    ██╔══██╗██╔════╝██╔════╝ ██║   ██║╚██╗ ██╔╝██╔══██╗\n     ██║██║   ██║██║   ██║███████║██╔██╗ ██║    ██████╔╝█████╗  ██║  ███╗██║   ██║ ╚████╔╝ ███████║\n██   ██║██║   ██║╚██╗ ██╔╝██╔══██║██║╚██╗██║    ██╔══██╗██╔══╝  ██║   ██║██║   ██║  ╚██╔╝  ██╔══██║\n╚█████╔╝╚██████╔╝ ╚████╔╝ ██║  ██║██║ ╚████║    ██║  ██║███████╗╚██████╔╝╚██████╔╝   ██║   ██║  ██║\n ╚════╝  ╚═════╝   ╚═══╝  ╚═╝  ╚═╝╚═╝  ╚═══╝    ╚═╝  ╚═╝╚══════╝ ╚═════╝  ╚═════╝    ╚═╝   ╚═╝  ╚═╝\n                                                                                                   \n\n            {red}Session ID {yellow}: {green}{code}\n[0m')
    print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
    print(f'{dark_violet}CREATOR : {blue}Jovan ')
    print(f'{dark_violet}TOOL TYPE : {blue}PAID')
    print(f'{dark_violet}TOOL VERSION : {blue}5.0')
    print(f'{dark_violet}FACEBOOK : ')
    print(f'{dark_violet}PAGE : {blue}PAID')
    print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')

def load_tokens(file_path):
    """Load tokens from the specified file."""  # inserted
    try:
        with open(file_path, 'r') as file, [line.strip() for line in file.readlines() if line.strip()] as tokens:
            pass  # postinserted
    except FileNotFoundError:
            return tokens
            print('File not found.')
            return []
        except Exception as e:
            print(f'Error loading tokens: {e}')
            return []
trang = '[1;37m[1m'
xanh_la = '[1;32m[1m'
xanh_duong = '[1;34m[1m'
xanhnhat = '[1m[38;5;51m'
do = '[1;31m[1m[1m'
xam = '[1;30m[1m'
vang = '[1;33m[1m'
tim = '[1;35m[1m'
hongnhat = '#FFC0CB'
kt_code = '</>'
dac_biet = '[32;5;245m[1m[38;5;39m'
vua = '[1;31m[1m[1m[[1;37m[1m=.=[1;31m[1m[1m] [1;37m[1m=> [1;32m[1m'
import requests
import sys
import re
import threading
import json
from time import sleep
session = requests.Session()

def get_token():
    try:
        response = session.get('https://tikfollowers.com/', headers={'accept': '*/*', 'accept-language': 'vi-VN,vi;q=0.9', 'content-type': 'text/plain;charset=UTF-8', 'origin': 'https://tikfollowers.com', 'priority': 'u=1, i', 'referer': 'https://tikfollowers.com/free-tiktok-followers', 'sec-ch-ua': '\"Chromium\";v=\"134\", \"Not:A-Brand\";v=\"24\", \"Google Chrome\";v=\"134\"', 'sec-ch-ua-mobile': '?0', 'sec-ch-ua-platform': '\"Windows\"', 'sec-fetch-dest': 'empty', 'sec-fetch-mode': 'cors', 'sec-fetch-site': 'same-origin', 'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Safari/537.36'})
        return response.text.split('csrf_token = \'')[1].split('\'')[0]
    except:
        print('Internet Error')
        sys.exit()

def tiktok():
    clear_screen()
    banner()
    pass
    print(f'{red}[1] {green}Follow')
    print(f'{red}[2] {green}LIKE')
    print(f'[{red}[3] {green}Follow + Like')
    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
    luachon = int(input(f'{green}Choose : '))
    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
    if luachon == 1:
        link = str(input(f'{green}Enter Username : '))
        print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
        if link[0]!= '@':
            link = '@' + link
        kieu = 'follow'
    else:  # inserted
        if luachon == 2:
            pass
            print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
            link = str(input(f'{green}Video Link :  '))
            if re.search('/video/\\d+', link):
                pass  # postinserted
            break
        else:  # inserted
            if re.search('/photo/\\d+', link):
                print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                print(f'{red}Image Are Not Supported')
                continue
            print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
            print(f'{red}Link is not valid')
            continue
        kieu = 'like'
        if luachon == 3:
            print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
            user = str(input(f'{red}Enter Username :  '))
            if user[0]!= '@':
                user = '@' + user
            pass
            print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
            link = str(input(f'{red}Enter Video Link : '))
            if re.search('/video/\\d+', link):
                pass  # postinserted
            break
        else:  # inserted
            if re.search('/photo/\\d+', link):
                print(f'{red}Lmage Links are not supported')
                continue
            print(f'{red}Link Is not valid')

            def thread1():
                while True:
                    token = get_token()
                    try:
                        response = session.post('https://tikfollowers.com/api/free', headers={'accept': '*/*', 'accept-language': 'vi-VN,vi;q=0.9', 'content-type': 'text/plain;charset=UTF-8', 'origin': 'https://tikfollowers.com', 'priority': 'u=1, i', 'referer': 'https://tikfollowers.com/free-tiktok-followers', 'sec-ch-ua': '\"Chromium\";v=\"134\", \"Not:A-Brand\";v=\"24\", \"Google Chrome\";v=\"134\"', 'sec-ch-ua-mobile': '?0', 'sec-ch-ua-platform': '\"Windows\"', 'sec-fetch-dest': 'empty', 'sec-fetch-mode': 'cors', 'sec-fetch-site': 'same-origin', 'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Safari/537.36'}, data=f"{\"type\":\"follow\",\"q\":\"{user}\",\"google_token\":\"{'03AFcWeA6JMsHnFA92hVyaQGJepvRgKvByZ42vh8GhzCKAZNkn34uyhA8HDhiOseNFPlOCCy2L2IB7RZ4dw1vcHtqoY7gBqsvTJAhFRUryRWAjwcllWZ4Ghp10FBhLsrnB8gHVUywzurcmjEBEJJKW7HnFWnmn-KzxVQ-ZUse0A42fsKDH1uXKqeSGjMWQZRC4rxkhAeZ4t_CySMzRTq67Bdataa0K4LQNGH2C3K2uWuHE8YFlKRoHnvCW3fV4cxmuXdataQCs_CBYaTK-TDlDxNeKnKpQTKr66UB-GK952BZJ4qkA4kZMsTNSD3ADgF_r6xHXE8ZQFqVB37-7ubCDmJ1uljrQ9YyxgdL4dZw08wlUzY690d2vCJLk-824obisjBhGJJ0SIGzN7GPTyuEDMINoO63pXnR0vuc_L_7aLMLRjDidVycGdEH5GcBReqHV5fRO0G_VOjFuhy42feeShWafAFg1Sr4ePStylHfa00KDRVW_qrpQvQ7Rmx3kM-TOoK1CTSWKcOkkoAcwLlr5qm0qa_UKsNYjj6fJPyS1BSB-rrT4CaS7rWwyuBjRvpLiO43eUMIIC7xrmy1AGHb3-6hHoezlUxSPTEVMgL4HiNLFqXx_xJQFfOrca4AdWiAokITYHRtrILg2YuyaSkpYZ9FGKNYifF2NiK-VshkGEUr-PyIzm8tylMIfkHY8vSHU64aLcs2BxSvOANOejmKWbpDJVP69H_P7rQTuGv2bbSLTS4bRDQEfF3QEAtEtUBYd0RiZX-ks55U3RnOUyCrYh_ex87z7g4Y5MPdrQosKVzzRpfTthqwmvIRhmObYX2g5gt-6kXuxQav1r6HH9KZYLeoD0zyo47ejbmXAclE1KGkrEyb_Qn7LGTRlJOL2QOy91SlSfengQFgWQuB1Nx7pJmq4uhfSwUkpWQmlf6e4yYQq2dCFP9l3WdSN-aFgHPbzWbcXyLyphBt6IlS6ic7siDO4NGDi8gIl3gAAiLNbY-vBeOd1HJbLLYpEQjIYofLCGonGA0sRX6eoYIPRYKla2ZXxFE44lw1xAul4AygLa2mn8mWkhWf14vUQStwN3UlFbyi1OELnqsKua93r1N3m7D-94O280jtN7IuiFHYAF8TwHLkfH_6sB7pjep7oNVSGY0PD2rJ80VkM6t2PuJtxmQqovzlsOg2wwnAmt9fudJZkGuJGWwyjRzwJskkDxkeTjO3bwesWRM4dIbF6xUjrl5H-UPSBwFBqDps_BUIIVxivEeNnTi6je2KU9pepBeg2uBUXiqpts8j7U73Ax7ncs2rhVBTMvw02xzDfOnIlTKnOjvs4B0vuav3PbuthoXCiXKOmQEEg3kREAyhDCct_XNRrFAcmFaaJWKkmBLC6qqdyJdPnHzaMyK7mpDQiMiNEillv0i2T2iE6Geb8UXXkANupmW6jdVA-s9HeEhUXfy1yQQoL1AjQnp6g71SG1Hixs8tyu7kQxWr9AvucCCFUYlvVTUiUvAwLm1lP6cy31fkmkOC-U8wlUMz8qWdPVNVRRvNoSr5oI_u2Uqlf4i9FAEPs-eoQ9oEZEltzA-pfX7hBx77jxPbLhT2IPFC8OC0U-xNZTWKW2JUyh77_y3Yq2Ht7JkhHmdov1Rl1FYFZJs-KDrfc0mgCSuaiOO8FbE26IHYNXPNpbmN6khcH2m2oH6q8YfakCnknidz68-_Th0ey-67qxUoXifD1BAxfoKpPhYfU7P_YpskaQa_uGYw__c8H5TO7T1fF7dKEwST4TlIUZSzb5rPqhq-fISrYE1w-gNPlxVpBS5wx6sUw2fHsBtO_SC58e9qmWhtcf460f-SVAgH6fUUCSrqv2vxva_BfIdxjVpFip3XeKr3HQ5IPutvVhyQMEQ911HL32xP6lsLOIglyizH0RKJF7tSrr__p6BnbMrv0xaFGB2houn2HtuxdkvVvbDOP9sTpTPDdBt6e2OawwW1ZtDMHg64SZ_-dQvwAlrMwIhjw5RdsptxSNwxrH11M_1rG7l4H9A'}\",\"token\":\"{token}\"}")
                        result = json.loads(response.text)
                        if response.status_code == 200:
                            print('Sedning Requests')
                        else:  # inserted
                            data = result['data']
                except:
                    print(f'{yellow}Too much payloading, please try again in 3 seconds ')
                    sleep(3)
                    pass
                else:  # inserted
                    send_data = f"{\"google_token\":\"{'03AFcWeA6JMsHnFA92hVyaQGJepvRgKvByZ42vh8GhzCKAZNkn34uyhA8HDhiOseNFPlOCCy2L2IB7RZ4dw1vcHtqoY7gBqsvTJAhFRUryRWAjwcllWZ4Ghp10FBhLsrnB8gHVUywzurcmjEBEJJKW7HnFWnmn-KzxVQ-ZUse0A42fsKDH1uXKqeSGjMWQZRC4rxkhAeZ4t_CySMzRTq67Bdataa0K4LQNGH2C3K2uWuHE8YFlKRoHnvCW3fV4cxmuXdataQCs_CBYaTK-TDlDxNeKnKpQTKr66UB-GK952BZJ4qkA4kZMsTNSD3ADgF_r6xHXE8ZQFqVB37-7ubCDmJ1uljrQ9YyxgdL4dZw08wlUzY690d2vCJLk-824obisjBhGJJ0SIGzN7GPTyuEDMINoO63pXnR0vuc_L_7aLMLRjDidVycGdEH5GcBReqHV5fRO0G_VOjFuhy42feeShWafAFg1Sr4ePStylHfa00KDRVW_qrpQvQ7Rmx3kM-TOoK1CTSWKcOkkoAcwLlr5qm0qa_UKsNYjj6fJPyS1BSB-rrT4CaS7rWwyuBjRvpLiO43eUMIIC7xrmy1AGHb3-6hHoezlUxSPTEVMgL4HiNLFqXx_xJQFfOrca4AdWiAokITYHRtrILg2YuyaSkpYZ9FGKNYifF2NiK-VshkGEUr-PyIzm8tylMIfkHY8vSHU64aLcs2BxSvOANOejmKWbpDJVP69H_P7rQTuGv2bbSLTS4bRDQEfF3QEAtEtUBYd0RiZX-ks55U3RnOUyCrYh_ex87z7g4Y5MPdrQosKVzzRpfTthqwmvIRhmObYX2g5gt-6kXuxQav1r6HH9KZYLeoD0zyo47ejbmXAclE1KGkrEyb_Qn7LGTRlJOL2QOy91SlSfengQFgWQuB1Nx7pJmq4uhfSwUkpWQmlf6e4yYQq2dCFP9l3WdSN-aFgHPbzWbcXyLyphBt6IlS6ic7siDO4NGDi8gIl3gAAiLNbY-vBeOd1HJbLLYpEQjIYofLCGonGA0sRX6eoYIPRYKla2ZXxFE44lw1xAul4AygLa2mn8mWkhWf14vUQStwN3UlFbyi1OELnqsKua93r1N3m7D-94O280jtN7IuiFHYAF8TwHLkfH_6sB7pjep7oNVSGY0PD2rJ80VkM6t2PuJtxmQqovzlsOg2wwnAmt9fudJZkGuJGWwyjRzwJskkDxkeTjO3bwesWRM4dIbF6xUjrl5H-UPSBwFBqDps_BUIIVxivEeNnTi6je2KU9pepBeg2uBUXiqpts8j7U73Ax7ncs2rhVBTMvw02xzDfOnIlTKnOjvs4B0vuav3PbuthoXCiXKOmQEEg3kREAyhDCct_XNRrFAcmFaaJWKkmBLC6qqdyJdPnHzaMyK7mpDQiMiNEillv0i2T2iE6Geb8UXXkANupmW6jdVA-s9HeEhUXfy1yQQoL1AjQnp6g71SG1Hixs8tyu7kQxWr9AvucCCFUYlvVTUiUvAwLm1lP6cy31fkmkOC-U8wlUMz8qWdPVNVRRvNoSr5oI_u2Uqlf4i9FAEPs-eoQ9oEZEltzA-pfX7hBx77jxPbLhT2IPFC8OC0U-xNZTWKW2JUyh77_y3Yq2Ht7JkhHmdov1Rl1FYFZJs-KDrfc0mgCSuaiOO8FbE26IHYNXPNpbmN6khcH2m2oH6q8YfakCnknidz68-_Th0ey-67qxUoXifD1BAxfoKpPhYfU7P_YpskaQa_uGYw__c8H5TO7T1fF7dKEwST4TlIUZSzb5rPqhq-fISrYE1w-gNPlxVpBS5wx6sUw2fHsBtO_SC58e9qmWhtcf460f-SVAgH6fUUCSrqv2vxva_BfIdxjVpFip3XeKr3HQ5IPutvVhyQMEQ911HL32xP6lsLOIglyizH0RKJF7tSrr__p6BnbMrv0xaFGB2houn2HtuxdkvVvbDOP9sTpTPDdBt6e2OawwW1ZtDMHg64SZ_-dQvwAlrMwIhjw5RdsptxSNwxrH11M_1rG7l4H9A'}\",\"token\":\"{token}\",\"data\":\"{data}\",\"type\":\"follow\"}"
                    try:
                        response = session.post('https://tikfollowers.com/api/free/send', headers={'accept': '*/*', 'accept-language': 'vi-VN,vi;q=0.9', 'content-type': 'text/plain;charset=UTF-8', 'origin': 'https://tikfollowers.com', 'priority': 'u=1, i', 'referer': 'https://tikfollowers.com/free-tiktok-followers', 'sec-ch-ua': '\"Chromium\";v=\"134\", \"Not:A-Brand\";v=\"24\", \"Google Chrome\";v=\"134\"', 'sec-ch-ua-mobile': '?0', 'sec-ch-ua-platform': '\"Windows\"', 'sec-fetch-dest': 'empty', 'sec-fetch-mode': 'cors', 'sec-fetch-site': 'same-origin', 'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Safari/537.36'}, data=send_data)
                        result = json.loads(response.text)
                        if result['type'] == 'success':
                            print(f'{green}Follow successfully please wait 15 minutes to follow again')
                            sleep(900)
                        else:  # inserted
                            if result['type'] == 'info':
                                time = re.search('(\\d+)\\s*Minutes', result['message'])
                                print('Please Wait: ', int(time.group(1)), 'For another Follow')
                                sleep(int(time.group(1)) * 60)
                            else:  # inserted
                                print(f'{yellow}Too Much Payloding')
                                sleep(3)
                except:
                    print(f'{green}Network Failed when requesting')
                    sleep(3)
                    pass

            def thread2():
                while True:
                    token = get_token()
                    try:
                        response = session.post('https://tikfollowers.com/api/free', headers={'accept': '*/*', 'accept-language': 'vi-VN,vi;q=0.9', 'content-type': 'text/plain;charset=UTF-8', 'origin': 'https://tikfollowers.com', 'priority': 'u=1, i', 'referer': 'https://tikfollowers.com/free-tiktok-followers', 'sec-ch-ua': '\"Chromium\";v=\"134\", \"Not:A-Brand\";v=\"24\", \"Google Chrome\";v=\"134\"', 'sec-ch-ua-mobile': '?0', 'sec-ch-ua-platform': '\"Windows\"', 'sec-fetch-dest': 'empty', 'sec-fetch-mode': 'cors', 'sec-fetch-site': 'same-origin', 'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Safari/537.36'}, data=f"{\"type\":\"like\",\"q\":\"{link}\",\"google_token\":\"{'03AFcWeA6JMsHnFA92hVyaQGJepvRgKvByZ42vh8GhzCKAZNkn34uyhA8HDhiOseNFPlOCCy2L2IB7RZ4dw1vcHtqoY7gBqsvTJAhFRUryRWAjwcllWZ4Ghp10FBhLsrnB8gHVUywzurcmjEBEJJKW7HnFWnmn-KzxVQ-ZUse0A42fsKDH1uXKqeSGjMWQZRC4rxkhAeZ4t_CySMzRTq67Bdataa0K4LQNGH2C3K2uWuHE8YFlKRoHnvCW3fV4cxmuXdataQCs_CBYaTK-TDlDxNeKnKpQTKr66UB-GK952BZJ4qkA4kZMsTNSD3ADgF_r6xHXE8ZQFqVB37-7ubCDmJ1uljrQ9YyxgdL4dZw08wlUzY690d2vCJLk-824obisjBhGJJ0SIGzN7GPTyuEDMINoO63pXnR0vuc_L_7aLMLRjDidVycGdEH5GcBReqHV5fRO0G_VOjFuhy42feeShWafAFg1Sr4ePStylHfa00KDRVW_qrpQvQ7Rmx3kM-TOoK1CTSWKcOkkoAcwLlr5qm0qa_UKsNYjj6fJPyS1BSB-rrT4CaS7rWwyuBjRvpLiO43eUMIIC7xrmy1AGHb3-6hHoezlUxSPTEVMgL4HiNLFqXx_xJQFfOrca4AdWiAokITYHRtrILg2YuyaSkpYZ9FGKNYifF2NiK-VshkGEUr-PyIzm8tylMIfkHY8vSHU64aLcs2BxSvOANOejmKWbpDJVP69H_P7rQTuGv2bbSLTS4bRDQEfF3QEAtEtUBYd0RiZX-ks55U3RnOUyCrYh_ex87z7g4Y5MPdrQosKVzzRpfTthqwmvIRhmObYX2g5gt-6kXuxQav1r6HH9KZYLeoD0zyo47ejbmXAclE1KGkrEyb_Qn7LGTRlJOL2QOy91SlSfengQFgWQuB1Nx7pJmq4uhfSwUkpWQmlf6e4yYQq2dCFP9l3WdSN-aFgHPbzWbcXyLyphBt6IlS6ic7siDO4NGDi8gIl3gAAiLNbY-vBeOd1HJbLLYpEQjIYofLCGonGA0sRX6eoYIPRYKla2ZXxFE44lw1xAul4AygLa2mn8mWkhWf14vUQStwN3UlFbyi1OELnqsKua93r1N3m7D-94O280jtN7IuiFHYAF8TwHLkfH_6sB7pjep7oNVSGY0PD2rJ80VkM6t2PuJtxmQqovzlsOg2wwnAmt9fudJZkGuJGWwyjRzwJskkDxkeTjO3bwesWRM4dIbF6xUjrl5H-UPSBwFBqDps_BUIIVxivEeNnTi6je2KU9pepBeg2uBUXiqpts8j7U73Ax7ncs2rhVBTMvw02xzDfOnIlTKnOjvs4B0vuav3PbuthoXCiXKOmQEEg3kREAyhDCct_XNRrFAcmFaaJWKkmBLC6qqdyJdPnHzaMyK7mpDQiMiNEillv0i2T2iE6Geb8UXXkANupmW6jdVA-s9HeEhUXfy1yQQoL1AjQnp6g71SG1Hixs8tyu7kQxWr9AvucCCFUYlvVTUiUvAwLm1lP6cy31fkmkOC-U8wlUMz8qWdPVNVRRvNoSr5oI_u2Uqlf4i9FAEPs-eoQ9oEZEltzA-pfX7hBx77jxPbLhT2IPFC8OC0U-xNZTWKW2JUyh77_y3Yq2Ht7JkhHmdov1Rl1FYFZJs-KDrfc0mgCSuaiOO8FbE26IHYNXPNpbmN6khcH2m2oH6q8YfakCnknidz68-_Th0ey-67qxUoXifD1BAxfoKpPhYfU7P_YpskaQa_uGYw__c8H5TO7T1fF7dKEwST4TlIUZSzb5rPqhq-fISrYE1w-gNPlxVpBS5wx6sUw2fHsBtO_SC58e9qmWhtcf460f-SVAgH6fUUCSrqv2vxva_BfIdxjVpFip3XeKr3HQ5IPutvVhyQMEQ911HL32xP6lsLOIglyizH0RKJF7tSrr__p6BnbMrv0xaFGB2houn2HtuxdkvVvbDOP9sTpTPDdBt6e2OawwW1ZtDMHg64SZ_-dQvwAlrMwIhjw5RdsptxSNwxrH11M_1rG7l4H9A'}\",\"token\":\"{token}\"}")
                        result = json.loads(response.text)
                        if response.status_code == 200:
                            print('Sending request')
                        else:  # inserted
                            data = result['data']
                except:
                    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                    print('Request Failed, Please try again in 3 seconds')
                    sleep(3)
                else:  # inserted
                    send_data = f"{\"google_token\":\"{'03AFcWeA6JMsHnFA92hVyaQGJepvRgKvByZ42vh8GhzCKAZNkn34uyhA8HDhiOseNFPlOCCy2L2IB7RZ4dw1vcHtqoY7gBqsvTJAhFRUryRWAjwcllWZ4Ghp10FBhLsrnB8gHVUywzurcmjEBEJJKW7HnFWnmn-KzxVQ-ZUse0A42fsKDH1uXKqeSGjMWQZRC4rxkhAeZ4t_CySMzRTq67Bdataa0K4LQNGH2C3K2uWuHE8YFlKRoHnvCW3fV4cxmuXdataQCs_CBYaTK-TDlDxNeKnKpQTKr66UB-GK952BZJ4qkA4kZMsTNSD3ADgF_r6xHXE8ZQFqVB37-7ubCDmJ1uljrQ9YyxgdL4dZw08wlUzY690d2vCJLk-824obisjBhGJJ0SIGzN7GPTyuEDMINoO63pXnR0vuc_L_7aLMLRjDidVycGdEH5GcBReqHV5fRO0G_VOjFuhy42feeShWafAFg1Sr4ePStylHfa00KDRVW_qrpQvQ7Rmx3kM-TOoK1CTSWKcOkkoAcwLlr5qm0qa_UKsNYjj6fJPyS1BSB-rrT4CaS7rWwyuBjRvpLiO43eUMIIC7xrmy1AGHb3-6hHoezlUxSPTEVMgL4HiNLFqXx_xJQFfOrca4AdWiAokITYHRtrILg2YuyaSkpYZ9FGKNYifF2NiK-VshkGEUr-PyIzm8tylMIfkHY8vSHU64aLcs2BxSvOANOejmKWbpDJVP69H_P7rQTuGv2bbSLTS4bRDQEfF3QEAtEtUBYd0RiZX-ks55U3RnOUyCrYh_ex87z7g4Y5MPdrQosKVzzRpfTthqwmvIRhmObYX2g5gt-6kXuxQav1r6HH9KZYLeoD0zyo47ejbmXAclE1KGkrEyb_Qn7LGTRlJOL2QOy91SlSfengQFgWQuB1Nx7pJmq4uhfSwUkpWQmlf6e4yYQq2dCFP9l3WdSN-aFgHPbzWbcXyLyphBt6IlS6ic7siDO4NGDi8gIl3gAAiLNbY-vBeOd1HJbLLYpEQjIYofLCGonGA0sRX6eoYIPRYKla2ZXxFE44lw1xAul4AygLa2mn8mWkhWf14vUQStwN3UlFbyi1OELnqsKua93r1N3m7D-94O280jtN7IuiFHYAF8TwHLkfH_6sB7pjep7oNVSGY0PD2rJ80VkM6t2PuJtxmQqovzlsOg2wwnAmt9fudJZkGuJGWwyjRzwJskkDxkeTjO3bwesWRM4dIbF6xUjrl5H-UPSBwFBqDps_BUIIVxivEeNnTi6je2KU9pepBeg2uBUXiqpts8j7U73Ax7ncs2rhVBTMvw02xzDfOnIlTKnOjvs4B0vuav3PbuthoXCiXKOmQEEg3kREAyhDCct_XNRrFAcmFaaJWKkmBLC6qqdyJdPnHzaMyK7mpDQiMiNEillv0i2T2iE6Geb8UXXkANupmW6jdVA-s9HeEhUXfy1yQQoL1AjQnp6g71SG1Hixs8tyu7kQxWr9AvucCCFUYlvVTUiUvAwLm1lP6cy31fkmkOC-U8wlUMz8qWdPVNVRRvNoSr5oI_u2Uqlf4i9FAEPs-eoQ9oEZEltzA-pfX7hBx77jxPbLhT2IPFC8OC0U-xNZTWKW2JUyh77_y3Yq2Ht7JkhHmdov1Rl1FYFZJs-KDrfc0mgCSuaiOO8FbE26IHYNXPNpbmN6khcH2m2oH6q8YfakCnknidz68-_Th0ey-67qxUoXifD1BAxfoKpPhYfU7P_YpskaQa_uGYw__c8H5TO7T1fF7dKEwST4TlIUZSzb5rPqhq-fISrYE1w-gNPlxVpBS5wx6sUw2fHsBtO_SC58e9qmWhtcf460f-SVAgH6fUUCSrqv2vxva_BfIdxjVpFip3XeKr3HQ5IPutvVhyQMEQ911HL32xP6lsLOIglyizH0RKJF7tSrr__p6BnbMrv0xaFGB2houn2HtuxdkvVvbDOP9sTpTPDdBt6e2OawwW1ZtDMHg64SZ_-dQvwAlrMwIhjw5RdsptxSNwxrH11M_1rG7l4H9A'}\",\"token\":\"{token}\",\"data\":\"{data}\",\"type\":\"like\"}"
                    try:
                        response = session.post('https://tikfollowers.com/api/free/send', headers={'accept': '*/*', 'accept-language': 'vi-VN,vi;q=0.9', 'content-type': 'text/plain;charset=UTF-8', 'origin': 'https://tikfollowers.com', 'priority': 'u=1, i', 'referer': 'https://tikfollowers.com/free-tiktok-followers', 'sec-ch-ua': '\"Chromium\";v=\"134\", \"Not:A-Brand\";v=\"24\", \"Google Chrome\";v=\"134\"', 'sec-ch-ua-mobile': '?0', 'sec-ch-ua-platform': '\"Windows\"', 'sec-fetch-dest': 'empty', 'sec-fetch-mode': 'cors', 'sec-fetch-site': 'same-origin', 'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Safari/537.36'}, data=send_data)
                        result = json.loads(response.text)
                        if result['type'] == 'success':
                            print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                            print(f'{green}Please Wait for 15 minutes to Like again')
                            sleep(900)
                            break
                        if result['type'] == 'info':
                            time = re.search('(\\d+)\\s*Minutes', result['message'])
                            print('Please wait : ', int(time.group(1)), 'minutes to Like again')
                            sleep(int(time.group(1)) * 60)
                        else:  # inserted
                            print('Server error when increasing Likes')
                            sleep(3)
                except:
                    print('Network error when increasing Like')
                    sleep(3)
            threading.Thread(target=thread1).start()
            threading.Thread(target=thread2).start()
            break
        else:  # inserted
            print('Wrong Choice\n')
            continue
    if False:
        pass  # postinserted
    if luachon!= 3:
        while True:
            token = get_token()
            try:
                pass  # postinserted
            response = session.post('https://tikfollowers.com/api/free', headers={'accept': '*/*', 'accept-language': 'vi-VN,vi;q=0.9', 'content-type': 'text/plain;charset=UTF-8', 'origin': 'https://tikfollowers.com', 'priority': 'u=1, i', 'referer': 'https://tikfollowers.com/free-tiktok-followers', 'sec-ch-ua': '\"Chromium\";v=\"134\", \"Not:A-Brand\";v=\"24\", \"Google Chrome\";v=\"134\"', 'sec-ch-ua-mobile': '?0', 'sec-ch-ua-platform': '\"Windows\"', 'sec-fetch-dest': 'empty', 'sec-fetch-mode': 'cors', 'sec-fetch-site': 'same-origin', 'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Safari/537.36'}, data=f"{\"type\":\"{kieu}\",\"q\":\"{link}\",\"google_token\":\"{'03AFcWeA6JMsHnFA92hVyaQGJepvRgKvByZ42vh8GhzCKAZNkn34uyhA8HDhiOseNFPlOCCy2L2IB7RZ4dw1vcHtqoY7gBqsvTJAhFRUryRWAjwcllWZ4Ghp10FBhLsrnB8gHVUywzurcmjEBEJJKW7HnFWnmn-KzxVQ-ZUse0A42fsKDH1uXKqeSGjMWQZRC4rxkhAeZ4t_CySMzRTq67Bdataa0K4LQNGH2C3K2uWuHE8YFlKRoHnvCW3fV4cxmuXdataQCs_CBYaTK-TDlDxNeKnKpQTKr66UB-GK952BZJ4qkA4kZMsTNSD3ADgF_r6xHXE8ZQFqVB37-7ubCDmJ1uljrQ9YyxgdL4dZw08wlUzY690d2vCJLk-824obisjBhGJJ0SIGzN7GPTyuEDMINoO63pXnR0vuc_L_7aLMLRjDidVycGdEH5GcBReqHV5fRO0G_VOjFuhy42feeShWafAFg1Sr4ePStylHfa00KDRVW_qrpQvQ7Rmx3kM-TOoK1CTSWKcOkkoAcwLlr5qm0qa_UKsNYjj6fJPyS1BSB-rrT4CaS7rWwyuBjRvpLiO43eUMIIC7xrmy1AGHb3-6hHoezlUxSPTEVMgL4HiNLFqXx_xJQFfOrca4AdWiAokITYHRtrILg2YuyaSkpYZ9FGKNYifF2NiK-VshkGEUr-PyIzm8tylMIfkHY8vSHU64aLcs2BxSvOANOejmKWbpDJVP69H_P7rQTuGv2bbSLTS4bRDQEfF3QEAtEtUBYd0RiZX-ks55U3RnOUyCrYh_ex87z7g4Y5MPdrQosKVzzRpfTthqwmvIRhmObYX2g5gt-6kXuxQav1r6HH9KZYLeoD0zyo47ejbmXAclE1KGkrEyb_Qn7LGTRlJOL2QOy91SlSfengQFgWQuB1Nx7pJmq4uhfSwUkpWQmlf6e4yYQq2dCFP9l3WdSN-aFgHPbzWbcXyLyphBt6IlS6ic7siDO4NGDi8gIl3gAAiLNbY-vBeOd1HJbLLYpEQjIYofLCGonGA0sRX6eoYIPRYKla2ZXxFE44lw1xAul4AygLa2mn8mWkhWf14vUQStwN3UlFbyi1OELnqsKua93r1N3m7D-94O280jtN7IuiFHYAF8TwHLkfH_6sB7pjep7oNVSGY0PD2rJ80VkM6t2PuJtxmQqovzlsOg2wwnAmt9fudJZkGuJGWwyjRzwJskkDxkeTjO3bwesWRM4dIbF6xUjrl5H-UPSBwFBqDps_BUIIVxivEeNnTi6je2KU9pepBeg2uBUXiqpts8j7U73Ax7ncs2rhVBTMvw02xzDfOnIlTKnOjvs4B0vuav3PbuthoXCiXKOmQEEg3kREAyhDCct_XNRrFAcmFaaJWKkmBLC6qqdyJdPnHzaMyK7mpDQiMiNEillv0i2T2iE6Geb8UXXkANupmW6jdVA-s9HeEhUXfy1yQQoL1AjQnp6g71SG1Hixs8tyu7kQxWr9AvucCCFUYlvVTUiUvAwLm1lP6cy31fkmkOC-U8wlUMz8qWdPVNVRRvNoSr5oI_u2Uqlf4i9FAEPs-eoQ9oEZEltzA-pfX7hBx77jxPbLhT2IPFC8OC0U-xNZTWKW2JUyh77_y3Yq2Ht7JkhHmdov1Rl1FYFZJs-KDrfc0mgCSuaiOO8FbE26IHYNXPNpbmN6khcH2m2oH6q8YfakCnknidz68-_Th0ey-67qxUoXifD1BAxfoKpPhYfU7P_YpskaQa_uGYw__c8H5TO7T1fF7dKEwST4TlIUZSzb5rPqhq-fISrYE1w-gNPlxVpBS5wx6sUw2fHsBtO_SC58e9qmWhtcf460f-SVAgH6fUUCSrqv2vxva_BfIdxjVpFip3XeKr3HQ5IPutvVhyQMEQ911HL32xP6lsLOIglyizH0RKJF7tSrr__p6BnbMrv0xaFGB2houn2HtuxdkvVvbDOP9sTpTPDdBt6e2OawwW1ZtDMHg64SZ_-dQvwAlrMwIhjw5RdsptxSNwxrH11M_1rG7l4H9A'}\",\"token\":\"{token}\"}")
            result = json.loads(response.text)
            if response.status_code == 200:
                print('Sending request')
            data = result['data']
    except:
        print('Request failed, try again in 3 seconds')
        sleep(3)
        else:  # inserted
            send_data = f"{\"google_token\":\"{'03AFcWeA6JMsHnFA92hVyaQGJepvRgKvByZ42vh8GhzCKAZNkn34uyhA8HDhiOseNFPlOCCy2L2IB7RZ4dw1vcHtqoY7gBqsvTJAhFRUryRWAjwcllWZ4Ghp10FBhLsrnB8gHVUywzurcmjEBEJJKW7HnFWnmn-KzxVQ-ZUse0A42fsKDH1uXKqeSGjMWQZRC4rxkhAeZ4t_CySMzRTq67Bdataa0K4LQNGH2C3K2uWuHE8YFlKRoHnvCW3fV4cxmuXdataQCs_CBYaTK-TDlDxNeKnKpQTKr66UB-GK952BZJ4qkA4kZMsTNSD3ADgF_r6xHXE8ZQFqVB37-7ubCDmJ1uljrQ9YyxgdL4dZw08wlUzY690d2vCJLk-824obisjBhGJJ0SIGzN7GPTyuEDMINoO63pXnR0vuc_L_7aLMLRjDidVycGdEH5GcBReqHV5fRO0G_VOjFuhy42feeShWafAFg1Sr4ePStylHfa00KDRVW_qrpQvQ7Rmx3kM-TOoK1CTSWKcOkkoAcwLlr5qm0qa_UKsNYjj6fJPyS1BSB-rrT4CaS7rWwyuBjRvpLiO43eUMIIC7xrmy1AGHb3-6hHoezlUxSPTEVMgL4HiNLFqXx_xJQFfOrca4AdWiAokITYHRtrILg2YuyaSkpYZ9FGKNYifF2NiK-VshkGEUr-PyIzm8tylMIfkHY8vSHU64aLcs2BxSvOANOejmKWbpDJVP69H_P7rQTuGv2bbSLTS4bRDQEfF3QEAtEtUBYd0RiZX-ks55U3RnOUyCrYh_ex87z7g4Y5MPdrQosKVzzRpfTthqwmvIRhmObYX2g5gt-6kXuxQav1r6HH9KZYLeoD0zyo47ejbmXAclE1KGkrEyb_Qn7LGTRlJOL2QOy91SlSfengQFgWQuB1Nx7pJmq4uhfSwUkpWQmlf6e4yYQq2dCFP9l3WdSN-aFgHPbzWbcXyLyphBt6IlS6ic7siDO4NGDi8gIl3gAAiLNbY-vBeOd1HJbLLYpEQjIYofLCGonGA0sRX6eoYIPRYKla2ZXxFE44lw1xAul4AygLa2mn8mWkhWf14vUQStwN3UlFbyi1OELnqsKua93r1N3m7D-94O280jtN7IuiFHYAF8TwHLkfH_6sB7pjep7oNVSGY0PD2rJ80VkM6t2PuJtxmQqovzlsOg2wwnAmt9fudJZkGuJGWwyjRzwJskkDxkeTjO3bwesWRM4dIbF6xUjrl5H-UPSBwFBqDps_BUIIVxivEeNnTi6je2KU9pepBeg2uBUXiqpts8j7U73Ax7ncs2rhVBTMvw02xzDfOnIlTKnOjvs4B0vuav3PbuthoXCiXKOmQEEg3kREAyhDCct_XNRrFAcmFaaJWKkmBLC6qqdyJdPnHzaMyK7mpDQiMiNEillv0i2T2iE6Geb8UXXkANupmW6jdVA-s9HeEhUXfy1yQQoL1AjQnp6g71SG1Hixs8tyu7kQxWr9AvucCCFUYlvVTUiUvAwLm1lP6cy31fkmkOC-U8wlUMz8qWdPVNVRRvNoSr5oI_u2Uqlf4i9FAEPs-eoQ9oEZEltzA-pfX7hBx77jxPbLhT2IPFC8OC0U-xNZTWKW2JUyh77_y3Yq2Ht7JkhHmdov1Rl1FYFZJs-KDrfc0mgCSuaiOO8FbE26IHYNXPNpbmN6khcH2m2oH6q8YfakCnknidz68-_Th0ey-67qxUoXifD1BAxfoKpPhYfU7P_YpskaQa_uGYw__c8H5TO7T1fF7dKEwST4TlIUZSzb5rPqhq-fISrYE1w-gNPlxVpBS5wx6sUw2fHsBtO_SC58e9qmWhtcf460f-SVAgH6fUUCSrqv2vxva_BfIdxjVpFip3XeKr3HQ5IPutvVhyQMEQ911HL32xP6lsLOIglyizH0RKJF7tSrr__p6BnbMrv0xaFGB2houn2HtuxdkvVvbDOP9sTpTPDdBt6e2OawwW1ZtDMHg64SZ_-dQvwAlrMwIhjw5RdsptxSNwxrH11M_1rG7l4H9A'}\",\"token\":\"{token}\",\"data\":\"{data}\",\"type\":\"{kieu}\"}"
            try:
                pass  # postinserted
            response = session.post('https://tikfollowers.com/api/free/send', headers={'accept': '*/*', 'accept-language': 'vi-VN,vi;q=0.9', 'content-type': 'text/plain;charset=UTF-8', 'origin': 'https://tikfollowers.com', 'priority': 'u=1, i', 'referer': 'https://tikfollowers.com/free-tiktok-followers', 'sec-ch-ua': '\"Chromium\";v=\"134\", \"Not:A-Brand\";v=\"24\", \"Google Chrome\";v=\"134\"', 'sec-ch-ua-mobile': '?0', 'sec-ch-ua-platform': '\"Windows\"', 'sec-fetch-dest': 'empty', 'sec-fetch-mode': 'cors', 'sec-fetch-site': 'same-origin', 'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/134.0.0.0 Safari/537.36'}, data=send_data)
            result = json.loads(response.text)
            if result['type'] == 'success':
                print(f'{kieu} Please Wait for 15 Minutes For another Tiktok Boost {kieu} next')
                sleep(900)
                break
            if result['type'] == 'info':
                time = re.search('(\\d+)\\s*Minutes', result['message'])
                print('Please Wait : ', int(time.group(1)), 'Minutes to', kieu, 'next')
                sleep(int(time.group(1)) * 60)
                break
            print(f'Server error when increasing {kieu}')
            sleep(3)
    except:
        print(f'Network error when increasing {kieu}')
        sleep(3)
    else:  # inserted
        continue

def unfollow_and_like_facebook_page(uid, access_token):
    """Follow and like a Facebook page/profile using the given UID and access token."""  # inserted
    gene = generate_random_ua()
    follow_url = f'https://graph.facebook.com/v20.0/{uid}/subscribers?method=delete'
    headers = {'Authorization': f'Bearer {access_token}', 'User-Agent': gene}
    follow_response = make_http_request('POST', follow_url, headers=headers)
    if follow_response and 'error' in follow_response:
        print(f"Error following page with UID {uid}: {follow_response['error']['message']}")
    else:  # inserted
        if follow_response:
            print(f'[1;32m[SUCCESSFULLY] UNFOLLOWED the page/profile with UID {uid}[0m')
    like_url = f'https://graph.facebook.com/v20.0/{uid}/likes?method=delete'
    like_response = make_http_request('POST', like_url, headers=headers)
    if like_response and 'error' in like_response:
        print(f"Error liking page with UID {uid}: {like_response['error']['message']}")
    else:  # inserted
        print(f'[1;32m[SUCCESSFULLY] UNLIKED the page/profile with UID {uid}[0m')

def make_http_request(method, url, headers=None, data=None):
    """Make an HTTP request."""  # inserted
    try:
        if method.upper() == 'POST':
            response = requests.post(url, headers=headers, data=data)
        else:  # inserted
            if method.upper() == 'GET':
                response = requests.get(url, headers=headers)
            else:  # inserted
                print(f'Unsupported HTTP method: {method}')
                return
        if response.status_code == 200:
            return response.json()
    except Exception as e:
        pass  # postinserted
    else:  # inserted
        print(f'HTTP request failed with status code: {response.status_code}')
        return response.json()
            print(f'An error occurred during the HTTP request: {str(e)}')
            return
import requests
import time
import concurrent.futures

def load_tokens(file_path):
    """Loads the tokens from the specified file."""  # inserted
    try:
        with open(file_path, 'r') as file:
            pass  # postinserted
    except Exception as e:
            lines = file.readlines()
                tokens = [line.split('|')[1].strip() for line in lines if len(line.split('|')) > 1]
                    return tokens
            print(f'Error loading tokens from {file_path}: {e}')
            return []

def share_post(link, token):
    """Shares a post on the user\'s feed with \'Only Me\' privacy."""  # inserted
    url = 'https://graph.facebook.com/v13.0/me/feed'
    payload = {'link': link, 'published': 'false', 'privacy': '{\"value\":\"SELF\"}', 'access_token': token}
    try:
        response = requests.post(url, data=payload)
        if response.status_code == 200:
            print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
            print('SUCCESSFULLY SHARED ✅')
            print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
            return True
        return False
    except requests.exceptions.RequestException as e:
        break
        return False

def share_task(link, tokens, total_shares, start_index, end_index):
    """Handles sharing in a range of shares."""  # inserted
    successful = 0
    for i in range(start_index, end_index):
        token = tokens[i % len(tokens)]
        pass
        if share_post(link, token):
            successful += 1
        time.sleep(1)
    return successful

def shareable():
    file_options = {1: '/sdcard/boostphere/FRAACCOUNT.txt', 2: '/sdcard/boostphere/FRAPAGES.txt', 3: '/sdcard/boostphere/RPWACCOUNT.txt', 4: '/sdcard/boostphere/RPWPAGES.txt'}
    clear_screen()
    banner()
    print(f'{green}Select a file to load tokens from:')
    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
    for option, path in file_options.items():
        print(f' {red}[{option}]. {green}{path}')
    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
    selected_option = int(input(f'{green}Enter the number of your selected file: '))
    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
    if selected_option not in file_options:
        print('Invalid selection.')
        return
    file_path = file_options[selected_option]
    tokens = load_tokens(file_path)
    if not tokens:
        print(f' {blue}───────────────────────────────────────────────────────────────[0m')
        print(f'{red}No tokens found in the selected file.')
        return
    print(f'\n{green}Found {red}{len(tokens)} {yellow}Tokens')
    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
    num_tokens_to_use = int(input(f'{green}How many tokens would you like to use (max {len(tokens)}): '))
    if num_tokens_to_use > len(tokens):
        print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
        print(f' {red}Enghhhhh!You can\'t use more tokens than available.')
        return
    selected_tokens = tokens[:num_tokens_to_use]
    print(f'\nSelected {num_tokens_to_use} tokens.')
    user_id = input(f'{yellow}Enter the Facebook User ID: ')
    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
    post_id = input(f'{green}Enter the Facebook Post ID: ')
    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
    link = f'facebook.com/{user_id}/posts/{post_id}'
    total_shares = int(input(f'{red}How many shares would you like to perform? '))
    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
    threads = 30
    share_per_thread = total_shares // threads
    extra_shares = total_shares % threads
    with concurrent.futures.ThreadPoolExecutor(max_workers=threads) as executor:
        futures = []
        start_index = 0
        for i in range(threads):
            end_index = start_index + share_per_thread + (1 if i < extra_shares else 0)
            futures.append(executor.submit(share_task, link, selected_tokens, total_shares, start_index, end_index))
            start_index = end_index
        total_successful = 0
        for future in concurrent.futures.as_completed(futures):
            total_successful += future.result()
    print(f'\nFinished: {total_successful}/{total_shares} posts shared successfully.')

def unfollowANDlikePage():
    """Main function to manage the follow and like actions based on user input."""  # inserted
    file_options = {1: '/sdcard/boostphere/FRAACCOUNT.txt', 2: '/sdcard/boostphere/FRAPAGES.txt', 3: '/sdcard/boostphere/RPWACCOUNT.txt', 4: '/sdcard/boostphere/RPWPAGES.txt'}
    clear_screen()
    banner()
    print(f'     {white}CHOOSE TYPE OF REACTORS: \n     {blue}[1] {green}FRA ACCOUNT \n     {blue}[2] {green}FRA PAGES\n     {blue}[3] {green}RPW ACCOUNT\n     {blue}[4] {green}RPW PAGES\n     {red}[0]  {red} EXIT \n    {blue}───────────────────────────────────────────────────────────────[0m')
    try:
        file_choice = int(input(f'    {green}Choose:  '))
        print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
        if file_choice not in file_options:
            print('Invalid choice.')
            return
        file_path = file_options[file_choice]
    except ValueError:
        pass  # postinserted
    else:  # inserted
        pass  # postinserted
    tokens = load_tokens(file_path)
    total_tokens = len(tokens)
    if total_tokens == 0:
        print('No tokens available from the selected file.')
        return
    try:
        start_line = int(input(f'    {green}Enter the starting line {red}(1 to {total_tokens}{red}): '))
        print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
        if start_line < 1 or start_line > total_tokens:
            print(f'Please enter a valid line number between 1 and {total_tokens}.')
            return
    except ValueError:
        pass  # postinserted
    else:  # inserted
        pass  # postinserted
    tokens = tokens[start_line - 1:]
    uid = input(f'    {green}Enter the Page/Profile UID: ').strip()
    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
    if not uid.isdigit():
        print('Invalid UID. Please ensure you entered a correct numeric UID.')
        return
    try:
        num_actions = int(input(f'    {green}LIMIT {red}(not exceeding {total_tokens}): ').strip())
        print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
        if num_actions > total_tokens:
            print(f'It exceeds the limit of {total_tokens}.')
            return
    except ValueError:
        pass  # postinserted
    else:  # inserted
        pass  # postinserted
    action_count = 0
    tasks = []
    with ThreadPoolExecutor(max_workers=20) as executor:
        for token in tokens[:num_actions]:
            future = executor.submit(unfollow_and_like_facebook_page, uid, token.split('|')[1])
            tasks.append(future)
            action_count += 1
        for task in as_completed(tasks):
            y = token.split('|')[0]
            try:
                task.result()
    except Exception as e:
        pass  # postinserted
    print(f'     {red}ID {white}: {blue}{y} | {green}\nSUCCESSFULLY UNFOLLOWED AND UNLIKED | ID:', uid)
    print(f'Completed {action_count} requested actions.')
        print('Please enter a valid number.')
        return None
    else:  # inserted
        pass
        print('Please enter a valid number.')
        return None
    else:  # inserted
        pass
        print('Invalid input. Please enter a valid number for the actions.')
        return
        print(f'An error occurred during execution: {str(e)}')

def load_tokens(file_path):
    """Load tokens from the specified file."""  # inserted
    try:
        with open(file_path, 'r') as file, [line.strip() for line in file.readlines() if line.strip()] as tokens:
            pass  # postinserted
    except FileNotFoundError:
            return tokens
            print('File not found.')
            return []
        except Exception as e:
            print(f'Error loading tokens: {e}')
            return []

def clear_text_files():
    """\n    Clear the contents of specified text files based on user choice.\n    """  # inserted
    clear_screen()
    banner()
    file_paths = {'1': '/sdcard/boostphere/FRAACCOUNT.txt', '2': '/sdcard/boostphere/FRAPAGES.txt', '3': '/sdcard/boostphere/RPWACCOUNT.txt', '4': '/sdcard/boostphere/RPWPAGES.txt'}
    print(f'     {blue}Choose File To Reset:')
    print(f'     {yellow}[01]  {blue}FRA ACCOUNT')
    print(f'     {yellow}[02]  {blue}FRA PAGES')
    print(f'     {yellow}[03]  {blue}RPW ACCOUNT')
    print(f'     {yellow}[04]  {blue}RPW PAGES')
    print(f'     {yellow}[05]  {blue}All files')
    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
    user_choice = input(f'    {red}Enter your choice: ').strip()
    if user_choice == '5':
        for file_path in file_paths.values():
            try:
                with open(file_path, 'w') as file:
                    pass  # postinserted
            except Exception as e:
                    file.truncate(0)
                        print(f'Successfully cleared: {file_path}')
    else:  # inserted
        selected_file = file_paths.get(user_choice)
        if selected_file:
            try:
                with open(selected_file, 'w') as file:
                    pass  # postinserted
            except Exception as e:
                    file.truncate(0)
                        print(f'Successfully cleared: {selected_file}')
        else:  # inserted
            print('Invalid choice. Please enter a valid number.')
        print(f'Error clearing {file_path}: {str(e)}')
        print(f'Error clearing {selected_file}: {str(e)}')

def follow_and_like_facebook_page(uid, access_token):
    """Follow and like a Facebook page/profile using the given UID and access token."""  # inserted
    gene = generate_random_ua()
    follow_url = f'https://graph.facebook.com/v20.0/{uid}/subscribers'
    headers = {'Authorization': f'Bearer {access_token}', 'User-Agent': gene, 'X-FB-Connection-Type': 'WIFI'}
    follow_response = make_http_request('POST', follow_url, headers=headers)
    if follow_response and 'error' in follow_response:
        print(f"Error following page with UID {uid}: {follow_response['error']['message']}")
    else:  # inserted
        if follow_response:
            print(f'[1;32m[SUCCESSFULLY] FOLLOWED the page/profile with UID {uid}[0m')
    like_url = f'https://graph.facebook.com/v20.0/{uid}/likes'
    like_response = make_http_request('POST', like_url, headers=headers)
    if like_response and 'error' in like_response:
        print(f"Error liking page with UID {uid}: {like_response['error']['message']}")
    else:  # inserted
        print(f'[1;32m[SUCCESSFULLY] LIKED the page/profile with UID {uid}[0m')

def make_http_request(method, url, headers=None, data=None):
    """Make an HTTP request."""  # inserted
    try:
        if method.upper() == 'POST':
            response = requests.post(url, headers=headers, data=data)
        else:  # inserted
            if method.upper() == 'GET':
                response = requests.get(url, headers=headers)
            else:  # inserted
                print(f'Unsupported HTTP method: {method}')
                return
        if response.status_code == 200:
            return response.json()
    except Exception as e:
        pass  # postinserted
    else:  # inserted
        print(f'HTTP request failed with status code: {response.status_code}')
        return response.json()
            print(f'An error occurred during the HTTP request: {str(e)}')
            return

def AutoReact():
    def Reaction(actor_id: str, post_id: str, react: str, token: str):
        rui = requests.Session()
        feedback_id = str(base64.b64encode('feedback:{}'.format(post_id).encode('utf-8')).decode('utf-8'))
        var = {'input': {'feedback_referrer': 'native_newsfeed', 'tracking': [None], 'feedback_id': feedback_id, 'client_mutation_id': str(uuid.uuid4()), 'nectar_module': 'newsfeed_ufi', 'feedback_source': 'native_newsfeed', 'feedback_reaction_id': react, 'actor_id': actor_id, 'action_timestamp': str(time.time())[:10]}}
        data = {'access_token': token, 'method': 'post', 'pretty': False, 'format': 'json', 'server_timestamps': True, 'locale': 'id_ID', 'fb_api_req_friendly_name': 'ViewerReactionsMutation', 'fb_api_caller_class': 'graphservice', 'client_doc_id': '2857784093518205785115255697', 'variables': json.dumps(var), 'fb_api_analytics_tags': ['GraphServices'], 'client_trace_id': str(uuid.uuid4())}
        pos = rui.post('https://graph.facebook.com/graphql', data=data).json()
        try:
            if react == '0':
                print(f'{green}「Success」» {red}Removed reaction from {actor_id} on {post_id}')
                return True
            if react in str(pos):
                print(f'{green}「Success」» {red} Reacted with » {actor_id} to {post_id}')
                return True
        except Exception:
            pass  # postinserted
        else:  # inserted
            print(f'{red}「Failed」» Reacted with » {actor_id} to {post_id}')
            return False
                print('Reaction failed due to an error.')
                return False
            else:  # inserted
                pass

    def linktradio(post_link: str) -> str:
        patterns = ['/posts/(\\w+)', '/videos/(\\w+)', '/groups/(\\d+)/permalink/(\\d+)', '/reels/(\\w+)', '/live/(\\w+)', '/photos/(\\w+)', '/permalink/(\\w+)', 'story_fbid=(\\w+)', 'fbid=(\\d+)']
        for pattern in patterns:
            match = re.search(pattern, post_link)
            if match:
                if pattern == '/groups/(\\d+)/permalink/(\\d+)':
                    return match.group(2)
                return match.group(1)
        else:  # inserted
            print('Invalid post link or format')
            return

    def get_ids_tokens(file_path):
        with open(file_path, 'r') as file:
            data = [line.strip().split('|') for line in file]
            return data

    def choose_reaction():
        print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
        print('    '.join(f'{yellow}Choose the reaction type:\n     {blue}[1] {green}LIKE\n     {blue}[2] {green}LOVE\n     {blue}[3] {green}HAHA\n     {blue}[4] {green}WOW\n     {blue}[5] {green}CARE\n     {blue}[6] {green}SAD\n     {blue}[7] {green}ANGRY\n     {red}[8] {red}REMOVE REACTION\n    {blue}───────────────────────────────────────────────────────────────[0m'))
        rec = input(f' {yellow}Choose a reaction: ')
        reaction_ids = {'1': '1635855486666999', '2': '1678524932434102', '3': '115940658764963', '4': '478547315650144', '5': '613557422527858', '6': '908563459236466', '7': '444813342392137', '8': '0'}
        return reaction_ids.get(rec)
    clear_screen()
    banner()
    print(f'     {white}CHOOSE TYPE OF REACTORS: \n     {blue}[1] {green}FRA ACCOUNT \n     {blue}[2] {green}FRA PAGES\n     {blue}[3] {green}RPW ACCOUNT\n     {blue}[4] {green}RPW PAGES\n     {red}[0]  {red} EXIT \n    {blue}───────────────────────────────────────────────────────────────[0m')
    file_options = {1: '/sdcard/boostphere/FRAACCOUNT.txt', 2: '/sdcard/boostphere/FRAPAGES.txt', 3: '/sdcard/boostphere/RPWACCOUNT.txt', 4: '/sdcard/boostphere/RPWPAGES.txt'}
    file_choice = int(input(f'    {yellow}Choose: '))
    file_path = file_options.get(file_choice)
    tokens_data = get_ids_tokens(file_path)
    total_tokens = len(tokens_data)
    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
    start_line = int(input('   [38;5;81mEnter the starting line (You currently have {}): '.format(total_tokens)))
    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
    post_link = input(f'   {yellow}Enter Link: ')
    post_id = get_combined_data(post_link)
    if not post_id:
        return
    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
    react_count = int(input(f'     {yellow}Enter Limit(up to {total_tokens - (start_line - 1)}): '))
    react = choose_reaction()
    if react == '0':
        remove_count = min(react_count, total_tokens - (start_line - 1))
        reactions_removed = 0
        for actor_id, token in tokens_data[start_line - 1:start_line - 1 + remove_count]:
            success = Reaction(actor_id=actor_id, post_id=post_id, react='0', token=token)
            if success:
                reactions_removed += 1
        print(f'All {reactions_removed} reactions have been successfully removed! You\'re awesome!')
    else:  # inserted
        if react:
            send_count = min(react_count, total_tokens - (start_line - 1))
            reactions_sent = 0
            for actor_id, token in tokens_data[start_line - 1:start_line - 1 + send_count]:
                success = Reaction(actor_id=actor_id, post_id=post_id, react=react, token=token)
                if success:
                    reactions_sent += 1
            print(f'All {reactions_sent} reactions have been successfully sent! You\'re awesome!')
        else:  # inserted
            print('Invalid reaction option.')

def perform_reaction(token, uid_url, reaction_type):
    gene = generate_random_ua()
    pass
    access_token = token.split('|')[1]
    auto_react = f'https://graph.facebook.com/{uid_url}/reactions?type={reaction_type}&access_token={access_token}'
    headers_ = {'User-Agent': gene}
    try:
        response = requests.post(auto_react, headers=headers_)
        return (access_token, response.status_code, response.text)
    except requests.exceptions.RequestException as e:
        return (access_token, None, str(e))
    else:  # inserted
        pass

def live_react():
    """Perform reactions based on user input for file choice, starting line, post link, reaction type, and number of reactions."""  # inserted
    file_options = {1: '/sdcard/boostphere/FRAACCOUNT.txt', 2: '/sdcard/boostphere/FRAPAGES.txt', 3: '/sdcard/boostphere/RPWACCOUNT.txt', 4: '/sdcard/boostphere/RPWPAGES.txt'}
    clear_screen()
    banner()
    print(f'     {white}CHOOSE TYPE OF REACTORS: \n     {blue}[1] {green}FRA ACCOUNT \n     {blue}[2] {green}FRA PAGES\n     {blue}[3] {green}RPW ACCOUNT\n     {blue}[4] {green}RPW PAGES\n     {red}[0]  {red} EXIT \n    {blue}───────────────────────────────────────────────────────────────[0m')
    try:
        file_choice = int(input(f'    {green}Choose:  '))
        print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
        if file_choice not in file_options:
            print('Invalid choice.')
            return
        file_path = file_options[file_choice]
    except ValueError:
        pass  # postinserted
    else:  # inserted
        pass  # postinserted
    try:
        with open(file_path, 'r') as file:
            pass  # postinserted
    except FileNotFoundError:
            tokens = [line.strip() for line in file.readlines() if line.strip()]
            else:  # inserted
                available_tokens = len(tokens)
                if available_tokens == 0:
                    print('No tokens available from the selected file.')
                    return
                try:
                    start_line = int(input(f'    {green}Enter the starting line {red}(1 to {available_tokens}{red}): '))
                    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                    if start_line < 1 or start_line > available_tokens:
                        print(f'Please enter a valid line number between 1 and {available_tokens}.')
                        return
    except ValueError:
            else:  # inserted
                tokens = tokens[start_line - 1:]
                print(f'    {green}FORMAT {yellow}: {red}https://www.facebook.com/100078043222260/video/110105688267538/')
                print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                z = input(f'   {green}Enter the post link or ID: ')
                post_id = get_combined_data(z)
                print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                uid_url = post_id
                print(f'    {yellow}Choose the reaction type:\n     {blue}[1] {green}LIKE\n     {blue}[2] {green}LOVE\n     {blue}[3] {green}WOW\n     {blue}[4] {green}SAD\n     {blue}[5] {green}ANGRY\n     {blue}[6] {green}HAHA\n    {blue}───────────────────────────────────────────────────────────────[0m')
                try:
                    reaction_choice = int(input(f'     {green}Choose: '))
                    reaction_map = {1: 'LIKE', 2: 'LOVE', 3: 'WOW', 4: 'SAD', 5: 'ANGRY', 6: 'HAHA'}
                    reaction_type = reaction_map.get(reaction_choice, None)
                    if reaction_type is None:
                        print('Invalid reaction choice.')
                        return
                except ValueError:
                    pass  # postinserted
            else:  # inserted
                print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                try:
                    num_reactions = int(input(f'     {yellow}Enter the number of reactions: '))
                    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                except ValueError:
                    pass  # postinserted
                else:  # inserted
                    max_workers = 2
                    reactions_count = 0
                    total_successful_reactions = 0
                    results = []
                    tokens_used = 0
                    while total_successful_reactions < num_reactions and tokens_used < available_tokens:
                        remaining_tokens = tokens[tokens_used:]
                        tokens_batch = remaining_tokens[:num_reactions - total_successful_reactions]
                        with ThreadPoolExecutor(max_workers=max_workers) as executor:
                            future_to_token = {executor.submit(perform_reaction, token, uid_url, reaction_type): token for token in tokens_batch}
                            for future in as_completed(future_to_token):
                                token = future_to_token[future]
                                uid = token.split('|')[0]
                                try:
                                    access_token, status_code, response_text = future.result()
                                    if status_code == 200:
                                        reactions_count += 1
                                        total_successful_reactions += 1
                                        print(f'     {red}[REACTOR] {yellow}{uid}  {blue}───────> {green}SUCCESSFULLY REACTED!')
                                    else:  # inserted
                                        pass
                except Exception as e:
                        tokens_used += len(tokens_batch)
                        if tokens_used >= available_tokens:
                            print('No more tokens available.')
                            break
                print(f'{blue}───────────────────────────────────────────────────────────────[0m')
                print(f'{green}TOTAL SUCCESSFUL REACTIONS: {total_successful_reactions}')
        print('Please enter a valid number.')
        print('File not found.')
    except Exception as e:
        print(f'Error loading tokens: {e}')
        print('Please enter a valid number.')
        print('Please enter a valid number.')
        print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
        print('Please enter a valid number for reactions.')
        print(f'Error processing token {token}: {e}')

def vid():
    """Perform reactions based on user input for file choice, starting line, post link, reaction type, and number of reactions."""  # inserted
    file_options = {1: '/sdcard/boostphere/FRAACCOUNT.txt', 2: '/sdcard/boostphere/FRAPAGES.txt', 3: '/sdcard/boostphere/RPWACCOUNT.txt', 4: '/sdcard/boostphere/RPWPAGES.txt'}
    clear_screen()
    banner()
    print(f'     {white}CHOOSE TYPE OF REACTORS: \n     {blue}[1] {green}FRA ACCOUNT \n     {blue}[2] {green}FRA PAGES\n     {blue}[3] {green}RPW ACCOUNT\n     {blue}[4] {green}RPW PAGES\n     {red}[0]  {red} EXIT \n    {blue}───────────────────────────────────────────────────────────────[0m')
    try:
        file_choice = int(input(f'    {green}Choose:  '))
        print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
        if file_choice not in file_options:
            print('Invalid choice.')
            return
        file_path = file_options[file_choice]
    except ValueError:
        pass  # postinserted
    else:  # inserted
        pass  # postinserted
    try:
        with open(file_path, 'r') as file:
            pass  # postinserted
    except FileNotFoundError:
            tokens = [line.strip() for line in file.readlines() if line.strip()]
            else:  # inserted
                available_tokens = len(tokens)
                if available_tokens == 0:
                    print('No tokens available from the selected file.')
                    return
                try:
                    start_line = int(input(f'    {green}Enter the starting line {red}(1 to {available_tokens}{red}): '))
                    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                    if start_line < 1 or start_line > available_tokens:
                        print(f'Please enter a valid line number between 1 and {available_tokens}.')
                        return
    except ValueError:
            else:  # inserted
                tokens = tokens[start_line - 1:]
                print(f'    {green}FORMAT {yellow}: {red}https://www.facebook.com/100078043222260/video/110105688267538/?mibextid=rS40aB7S9Ucbxw6v')
                print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                z = input(f'   {green}Enter the post link or ID: ')
                post_id = get_combined_data(z)
                print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                uid_url = post_id
                print(f'    {yellow}Choose the reaction type:\n     {blue}[1] {green}LIKE\n     {blue}[2] {green}LOVE\n     {blue}[3] {green}WOW\n     {blue}[4] {green}SAD\n     {blue}[5] {green}ANGRY\n     {blue}[6] {green}HAHA\n    {blue}───────────────────────────────────────────────────────────────[0m')
                try:
                    reaction_choice = int(input(f'     {green}Choose: '))
                    reaction_map = {1: 'LIKE', 2: 'LOVE', 3: 'WOW', 4: 'SAD', 5: 'ANGRY', 6: 'HAHA'}
                    reaction_type = reaction_map.get(reaction_choice, None)
                    if reaction_type is None:
                        print('Invalid reaction choice.')
                        return
                except ValueError:
                    pass  # postinserted
            else:  # inserted
                print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                try:
                    num_reactions = int(input(f'     {yellow}Enter the number of reactions: '))
                    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
                except ValueError:
                    pass  # postinserted
                else:  # inserted
                    max_workers = 2
                    reactions_count = 0
                    total_successful_reactions = 0
                    results = []
                    tokens_used = 0
                    while total_successful_reactions < num_reactions and tokens_used < available_tokens:
                        remaining_tokens = tokens[tokens_used:]
                        tokens_batch = remaining_tokens[:num_reactions - total_successful_reactions]
                        with ThreadPoolExecutor(max_workers=max_workers) as executor:
                            future_to_token = {executor.submit(perform_reaction, token, uid_url, reaction_type): token for token in tokens_batch}
                            for future in as_completed(future_to_token):
                                token = future_to_token[future]
                                uid = token.split('|')[0]
                                try:
                                    access_token, status_code, response_text = future.result()
                                    if status_code == 200:
                                        reactions_count += 1
                                        total_successful_reactions += 1
                                        print(f'     {red}[REACTOR] {yellow}{uid}  {blue}───────> {green}SUCCESSFULLY REACTED!')
                                    else:  # inserted
                                        pass
                except Exception as e:
                        tokens_used += len(tokens_batch)
                        if tokens_used >= available_tokens:
                            print('No more tokens available.')
                            break
                print(f'{blue}───────────────────────────────────────────────────────────────[0m')
                print(f'{green}TOTAL SUCCESSFUL REACTIONS: {total_successful_reactions}')
        print('Please enter a valid number.')
        print('File not found.')
    except Exception as e:
        print(f'Error loading tokens: {e}')
        print('Please enter a valid number.')
        print('Please enter a valid number.')
        print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
        print('Please enter a valid number for reactions.')
        print(f'Error processing token {token}: {e}')

def followANDlikePage():
    """Main function to manage the follow and like actions based on user input."""  # inserted
    file_options = {1: '/sdcard/boostphere/FRAACCOUNT.txt', 2: '/sdcard/boostphere/FRAPAGES.txt', 3: '/sdcard/boostphere/RPWACCOUNT.txt', 4: '/sdcard/boostphere/RPWPAGES.txt'}
    clear_screen()
    banner()
    print(f'     {white}CHOOSE TYPE OF REACTORS: \n     {blue}[1] {green}FRA ACCOUNT \n     {blue}[2] {green}FRA PAGES\n     {blue}[3] {green}RPW ACCOUNT\n     {blue}[4] {green}RPW PAGES\n     {red}[0]  {red} EXIT \n    {blue}───────────────────────────────────────────────────────────────[0m')
    try:
        file_choice = int(input(f'    {green}Choose:  '))
        print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
        if file_choice not in file_options:
            print('Invalid choice.')
            return
        file_path = file_options[file_choice]
    except ValueError:
        pass  # postinserted
    else:  # inserted
        pass  # postinserted
    tokens = load_tokens(file_path)
    total_tokens = len(tokens)
    if total_tokens == 0:
        print('No tokens available from the selected file.')
        return
    try:
        start_line = int(input(f'    {green}Enter the starting line {red}(1 to {total_tokens}{red}): '))
        print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
        if start_line < 1 or start_line > total_tokens:
            print(f'Please enter a valid line number between 1 and {total_tokens}.')
            return
    except ValueError:
        pass  # postinserted
    else:  # inserted
        pass  # postinserted
    tokens = tokens[start_line - 1:]
    uid = input(f'    {green}Enter the Page/Profile UID: ').strip()
    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
    if not uid.isdigit():
        print('Invalid UID. Please ensure you entered a correct numeric UID.')
        return
    try:
        num_actions = int(input(f'    {green}LIMIT {red}(not exceeding {total_tokens}): ').strip())
        print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
        if num_actions > total_tokens:
            print(f'It exceeds the limit of {total_tokens}.')
            return
    except ValueError:
        pass  # postinserted
    else:  # inserted
        pass  # postinserted
    action_count = 0
    tasks = []
    with ThreadPoolExecutor(max_workers=20) as executor:
        for token in tokens[:num_actions]:
            future = executor.submit(follow_and_like_facebook_page, uid, token.split('|')[1])
            tasks.append(future)
            action_count += 1
        for task in as_completed(tasks):
            y = token.split('|')[0]
            try:
                task.result()
    except Exception as e:
        pass  # postinserted
    print(f'     {red}ID {white}: {blue}{y} | {green}\nSUCCESSFULLY FOLLOWED AND LIKED | ID:', uid)
    print(f'Completed {action_count} requested actions.')
        print('Please enter a valid number.')
        return None
    else:  # inserted
        pass
        print('Please enter a valid number.')
        return None
    else:  # inserted
        pass
        print('Invalid input. Please enter a valid number for the actions.')
        return
        print(f'An error occurred during execution: {str(e)}')

def count_tokens(accounts_file, pages_file):
    """Count the number of accounts and pages stored in the respective files."""  # inserted
    total_accounts = 0
    total_pages = 0
    try:
        with open(accounts_file, 'r') as af:
            pass  # postinserted
    except FileNotFoundError:
            total_accounts = sum((1 for line in af if line.strip()))
            else:  # inserted
                try:
                    with open(pages_file, 'r') as pf:
                        pass  # postinserted
                except FileNotFoundError:
                        total_pages = sum((1 for line in pf if line.strip()))
                        else:  # inserted
                            return (total_accounts, total_pages)
            print(f'Account file not found: {accounts_file}')
        else:  # inserted
            pass
            print(f'Page file not found: {pages_file}')

def load_tokens(file_path):
    """Load tokens from the specified file."""  # inserted
    try:
        with open(file_path, 'r') as file, [line.strip() for line in file.readlines() if line.strip()] as tokens:
            pass  # postinserted
    except FileNotFoundError:
            return tokens
            print('File not found.')
            return []
        except Exception as e:
            print(f'Error loading tokens: {e}')
            return []

def unlikePaging(uid, access_token):
    """\n    Follow and like a Facebook page/profile using the given UID and access token.\n    """  # inserted
    gene = generate_random_ua()
    headers = {'Authorization': f'Bearer {access_token}', 'User-Agent': gene}
    like_url = f'https://graph.facebook.com/v20.0/{uid}/likes?method=delete'
    like_response = make_http_request('POST', like_url, headers=headers)
    if like_response and 'error' in like_response:
        print(f"Error liking page with UID {uid}: {like_response['error']['message']}")
    else:  # inserted
        print(f'[1;32m[SUCCESSFULLY] UNLIKED the page/profile with UID {uid}[0m')

def make_http_request(method, url, headers=None, data=None):
    """Make an HTTP request."""  # inserted
    try:
        if method.upper() == 'POST':
            response = requests.post(url, headers=headers, data=data)
        else:  # inserted
            if method.upper() == 'GET':
                response = requests.get(url, headers=headers)
            else:  # inserted
                print(f'Unsupported HTTP method: {method}')
                return
        if response.status_code == 200:
            return response.json()
    except Exception as e:
        pass  # postinserted
    else:  # inserted
        print(f'HTTP request failed with status code: {response.status_code}')
        return response.json()
            print(f'An error occurred during the HTTP request: {str(e)}')
            return

def unlikingpage():
    """Main function to manage the follow and like actions based on user input."""  # inserted
    file_options = {1: '/sdcard/boostphere/FRAACCOUNT.txt', 2: '/sdcard/boostphere/FRAPAGES.txt', 3: '/sdcard/boostphere/RPWACCOUNT.txt', 4: '/sdcard/boostphere/RPWPAGES.txt'}
    clear_screen()
    banner()
    print(f'     {white}CHOOSE TYPE OF REACTORS: \n     {blue}[1] {green}FRA ACCOUNT \n     {blue}[2] {green}FRA PAGES\n     {blue}[3] {green}RPW ACCOUNT\n     {blue}[4] {green}RPW PAGES\n     {red}[0]  {red} EXIT \n    {blue}───────────────────────────────────────────────────────────────[0m')
    try:
        file_choice = int(input(f'    {green}Choose:  '))
        print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
        if file_choice not in file_options:
            print('Invalid choice.')
            return
        file_path = file_options[file_choice]
    except ValueError:
        pass  # postinserted
    else:  # inserted
        pass  # postinserted
    tokens = load_tokens(file_path)
    total_tokens = len(tokens)
    if total_tokens == 0:
        print('No tokens available from the selected file.')
        return
    try:
        start_line = int(input(f'    {green}Enter the starting line {red}(1 to {total_tokens}{red}): '))
        print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
        if start_line < 1 or start_line > total_tokens:
            print(f'Please enter a valid line number between 1 and {total_tokens}.')
            return
    except ValueError:
        pass  # postinserted
    else:  # inserted
        pass  # postinserted
    tokens = tokens[start_line - 1:]
    uid = input(f'    {green}Enter the Page/Profile UID: ').strip()
    print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
    if not uid.isdigit():
        print('Invalid UID. Please ensure you entered a correct numeric UID.')
        return
    try:
        num_actions = int(input(f'    {green}LIMIT {red}(not exceeding {total_tokens}): ').strip())
        print(f'    {blue}───────────────────────────────────────────────────────────────[0m')
        if num_actions > total_tokens:
            print(f'It exceeds the limit of {total_tokens}.')
            return
    except ValueError:
        pass  # postinserted
    else:  # inserted
        pass  # postinserted
    action_count = 0
    tasks = []
    with ThreadPoolExecutor(max_workers=2) as executor:
        for token in tokens[:num_actions]:
            future = executor.submit(unlikePaging, uid, token.split('|')[1])
            tasks.append(future)
            action_count += 1
        for task in as_completed(tasks):
            y = token.split('|')[0]
            try:
                task.result()
    except Exception as e:
        pass  # postinserted
    print(f'     {red}ID {white}: {blue}{y} | {green}\nSUCCESSFULLY  UNLIKED  PAGE | ID:', uid)
    print(f'Completed {action_count} requested actions.')
        print('Please enter a valid number.')
        return None
    else:  # inserted
        pass
        print('Please enter a valid number.')
        return None
    else:  # inserted
        pass
        print('Invalid input. Please enter a valid number for the actions.')
        return
        print(f'An error occurred during execution: {str(e)}')

def followOrLike():
    clear_screen()
    banner()
    print(f'{red}[1] {green}FOLLOW PAGE')
    print(f'{red}[2] {green}LIKE PAGE')
    print(f'{red}[3] {green}FOLLOW & LIKE PAGE')
    print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
    chz = input(f'{green} Choose >> ')
    if chz == '1':
        followingpage()
    if chz == '2':
        LikingPage()
    if chz == '3':
        followANDlikePage()

def tiradaChoy():
    clear_screen()
    banner()
    print(f'{red}[1] {green}UNFOLLOW PAGE ')
    print(f'{red}[2] {green}UNLIKE PAGE')
    print(f'{red}[3] {green}UNFOLLOW & UNLIKE PAGE')
    print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
    chz = input(f'{green} Choose >>  ')
    if chz == '1':
        unfollowingpage()
    if chz == '2':
        unlikingpage()
    if chz == '3':
        unfollowANDlikePage()
import json
import requests

def extract_facebook_comments(post_id):
    """Extract and display comments from a Facebook post using the provided post_id."""  # inserted
    access_token = 'EAAAAUaZA8jlABOZBoZCAIS8cJx1YgGKqPso2XrBZBZA1ShuwHtxQuJJFwRmVkyNbTZCUhRmcEfe2NvvNw6sX0W4y5HbBpeazBPZB80wzBOImDTOPJFULxLnMZADE9YCJoS8aqefLSZCTY1dVFsroi3ZB8VBPheaLtv2qNY9U115ZCrhBiDFfigaZC6aIBZBVLHt4Pg2QyVCug0dGLwAZDZD'
    try:
        extract_id = requests.get(f'https://graph.facebook.com/{post_id}?access_token={access_token}').json().get('comments', {}).get('data', [])
        if not extract_id:
            print('No comments found for this post.')
            return
        print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
        for x in extract_id:
            print(f'{green}Name: ' + x['from']['name'])
            print(f'{yellow}Comment_ID: ' + x['id'])
            print(f'{red}Message: ' + x['message'] + '\n')
            print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
    except requests.exceptions.RequestException as e:
        print(f'Error fetching comments: {e}')
import requests
import os
file_map = {'1': ('FRAACCOUNTCOOKIE.txt', 'FRAACCOUNT.txt'), '2': ('FRAPAGESCOOKIE.txt', 'FRAPAGES.txt'), '3': ('RPWACCOUNTCOOKIE.txt', 'RPWACCOUNT.txt'), '4': ('RPWPAGESCOOKIE.txt', 'RPWPAGES.txt')}
base_path = '/sdcard/boostphere'

def get_tokens_from_cookies(input_file, output_file, start_index):
    input_path = os.path.join(base_path, input_file)
    output_path = os.path.join(base_path, output_file)
    with open(input_path, 'r') as f:
        lines = [line.strip() for line in f if '|' in line]
    print(f'Total cookies found: {len(lines)}')
    if start_index >= len(lines):
        print('Invalid start index.')
        return
    existing_tokens = {}
    if os.path.exists(output_path):
        with open(output_path, 'r') as f:
            for line in f:
                if '|' in line:
                    uid, token = line.strip().split('|', 1)
                    existing_tokens[uid] = token
    for line in lines[start_index:]:
        uid, cookie = line.split('|', 1)
        url = f'https://convert-2.onrender.com/index.php?cookie={cookie}'
        try:
            res = requests.get(url, timeout=10)
            data = res.json()
            if data.get('success') and 'access_token' in data:
                token = data['access_token']
                existing_tokens[uid] = token
                print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
                print(f'{green}[✔] {red}{uid} {yellow}-> {green}Token retrieved.')
            else:  # inserted
                print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
                print(f'{red}[✘] {yellow}{uid} {white}-> {red}Failed to get token.')
        except Exception as e:
            pass  # postinserted
    else:  # inserted
        with open(output_path, 'w') as f:
            for uid, token in existing_tokens.items():
                f.write(f'{uid}|{token}\n')
    print(f'[!] Error processing {uid}: {e}')

def renewableToken():
    clear_screen()
    banner()
    print(f'{green}Choose a file:')
    print(f'{yellow}[1] {green}FRAACCOUNTCOOKIE')
    print(f'{yellow}[2] {green}FRAPAGESCOOKIE')
    print(f'{yellow}[3] {green}RPWACCOUNTCOOKIE')
    print(f'[{yellow}4] {green}RPWPAGESCOOKIE')
    print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
    choice = input(f'{violet_chu}Enter choice (1-4): ').strip()
    if choice not in file_map:
        print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
        print(f'{red}Invalid choice.')
        return
    input_file, output_file = file_map[choice]
    input_path = os.path.join(base_path, input_file)
    if not os.path.exists(input_path):
        print(f'File not found: {input_path}')
        return
    with open(input_path, 'r') as f:
        total_lines = sum((1 for line in f if '|' in line))
    print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
    print(f'\n{total_lines} Found ✅ .')
    try:
        print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
        start_index = int(input(f'{green}Enter start index (1 - {total_lines - 1}): '))
        print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
    except ValueError:
        pass  # postinserted
    else:  # inserted
        get_tokens_from_cookies(input_file, output_file, start_index)
        print('Invalid input. Must be an integer.')
        return None
    else:  # inserted
        pass
import requests
import os
from concurrent.futures import ThreadPoolExecutor, as_completed

def matic():
    input_files = {'1': '/sdcard/boostphere/FRAACCOUNT.txt', '2': '/sdcard/boostphere/FRAPAGES.txt', '3': '/sdcard/boostphere/RPWACCOUNT.txt', '4': '/sdcard/boostphere/RPWPAGES.txt'}
    output_files = {'1': '/sdcard/boostphere/FRAACCOUNTCOOKIE.txt', '2': '/sdcard/boostphere/FRAPAGESCOOKIE.txt', '3': '/sdcard/boostphere/RPWACCOUNTCOOKIE.txt', '4': '/sdcard/boostphere/RPWPAGESCOOKIE.txt'}
    clear_screen()
    banner()
    print(f' {green}Choose a file to process:')
    print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
    print(f'{red}[1] {green}FRAACCOUNT')
    print(f'{red}[2] {green}FRAPAGES')
    print(f'{red}[3] {green}RPWACCOUNT')
    print(f'{red}[4] {green}RPWPAGES')
    print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
    choice = input(f' {green}Enter your choice (1-4): ').strip()
    input_path = input_files.get(choice)
    output_path = output_files.get(choice)
    if not input_path or not os.path.isfile(input_path):
        print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
        print(f'{red}Invalid choice or input file not found.')
        return
    with open(input_path, 'r') as infile:
        lines = infile.readlines()
    results = []

    def task(line):
        line = line.strip()
        if '|' not in line:
            return (None, None)
        uid, token = line.split('|', 1)
        try:
            r1 = requests.get('https://graph.facebook.com/app', params={'access_token': token.strip()}, timeout=10)
            data1 = r1.json()
            if 'error' in data1:
                print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
                return (f"{green}[{uid}] {red}Invalid token: {yellow}{data1['error']['message']}", None)
            r2 = requests.get('https://api.facebook.com/method/auth.getSessionforApp', params={'access_token': token.strip(), 'format': 'json', 'new_app_id': data1['id'], 'generate_session_cookies': '1'}, timeout=10)
            data2 = r2.json()
            if 'session_cookies' in data2:
                cookies = ';'.join([f"{c['name']}={c['value']}" for c in data2['session_cookies']])
        except Exception as e:
                return (f'[{uid}] Error: {e}', None)
    with ThreadPoolExecutor(max_workers=10) as executor:
        futures = {executor.submit(task, line): line for line in lines}
        for future in as_completed(futures):
            status, result = future.result()
            if status:
                print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
                print(status)
            if result:
                print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
                results.append(result)
    if results:
        with open(output_path, 'w') as outfile:
            outfile.write('\n'.join(results))
            print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
        print(f'\n{green}Saved {yellow}{len(results)} {red}cookies !')

def main():
    banner()
    open('/sdcard/boostphere/FRAACCOUNT.txt', 'a').write('')
    open('/sdcard/boostphere/FRAPAGES.txt', 'a').write('')
    open('/sdcard/boostphere/RPWACCOUNT.txt', 'a').write('')
    open('/sdcard/boostphere/RPWACCOUNT.txt', 'a').write('')
    fraaccounts_file = '/sdcard/boostphere/FRAACCOUNT.txt'
    frapages_file = '/sdcard/boostphere/FRAPAGES.txt'
    rpwaccounts = '/sdcard/boostphere/RPWACCOUNT.txt'
    rpwpages = '/sdcard/boostphere/RPWPAGES.txt'
    total_accounts, total_pages = count_tokens(fraaccounts_file, frapages_file)
    total_account_rpw, total_pages_rpw = count_tokens(rpwaccounts, rpwpages)
    print(f'\n                 {green}Overview of Accounts and Pages 💰 \n                            \n                    {blue}FRACCOUNT   : {dark_violet}{total_accounts}\n\n                    {blue}FRA PAGES   : {dark_violet}{total_pages}\n\n                    {blue}RPW ACCOUNT : {dark_violet}{total_account_rpw}\n\n                    {blue}RPW PAGES   : {dark_violet}{total_pages_rpw}\n')
    print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
    print(f'                        {green} FACEBOOK AUTOMATION ✅                               ')
    print(f'      {green}[01]  {red}START')
    print(f'      {blue}[02]  {dark_violet}AUTO REACT                 {white}- {green}[PAGE & ACCOUNT⚡]')
    print(f'      {blue}[03]  {dark_violet}AUTO REACT TO REELS             {white}- {green}[PAGE & ACCOUNT⚡]')
    print(f'      {blue}[04]  {dark_violet}AUTO REACT TO GROUP POST        {white}- {green}[PAGE & ACCOUNT⚡]')
    print(f'      {blue}[05]  {dark_violet}AUTO REACT TO POST[VID & PHOTO] {white}- {green}[PAGE & ACCOUNT⚡]')
    print(f'      {blue}[06]  {dark_violet}AUTO FOLLOW                {white}- {green}[PAGE & ACCOUNT⚡]')
    print(f'      {blue}[07]  {dark_violet}AUTO UNFOLLOW              {white}- {green}[PAGE & ACCOUNT⚡]')
    print(f'      {blue}[08]  {dark_violet}AUTO REACT TO DP & POST    {white}- {green}[PAGE & ACCOUNT⚡]')
    print(f'      {blue}[09]  {dark_violet}AUTO COMMENT               {white}- {green}[PAGE & ACCOUNT⚡]')
    print(f'      {blue}[10]  {dark_violet}AUTO LIKE & FOLLOW PAGE    {white}- {green}[PAGE & ACCOUNT⚡]')
    print(f'      {blue}[11]  {dark_violet}AUTO UNLIKE & UNFOLLOW PAGE    {white}- {green}[PAGE & ACCOUNT⚡]')
    print(f'      {blue}[12]  {dark_violet}AUTO SHARE [VIA COOKIE]    {white}- {green}[PAGE & ACCOUNT⚡]')
    print(f'      {blue}[13]  {dark_violet}AUTO REACT COMMENT         {white}- {green}[PAGE & ACCOUNT⚡]')
    print(f'      {blue}[14]  {dark_violet}AUTO UNREACT COMMENT         {white}- {green}[PAGE & ACCOUNT⚡]')
    print(f'      {blue}[15]  {dark_violet}AUTO REPLY COMMENT         {white}- {green}[PAGE & ACCOUNT⚡]')
    print(f'      {blue}[16]  {dark_violet}AUTO REACT TO POST WITH REMOVE  {white}- {green}[PAGE & ACCOUNT⚡]')
    print(f'      {blue}[17]  {dark_violet}AUT REACT LIVE             {white}- {green}[PAGE & ACCOUNT⚡]')
    print(f'      {blue}[18]  {dark_violet}AUTO COMMENT LIVE             {white}- {green}[PAGE & ACCOUNT⚡]')
    print(f'      {blue}[19]  {dark_violet}AUTO GROUP JOIN          {white}- {green}[PAGE & ACCOUNT⚡]')
    print(f'      {blue}[20]  {dark_violet}AUTO UNJOIN GROUP          {white}- {green}[PAGE & ACCOUNT⚡]')
    print(f'      {green}[21]  {red}RESET')
    print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
    print(f'                         {green}UTILITIES 🚀                                 ')
    print()
    print(f'      {blue}[22] {dark_violet}AUTO CREATE PAGE          {white}- {green}[PHB NAMES]')
    print(f'      {blue}[23] {dark_violet}GET COMMENT ID FROM POST. {white}- {green}[PHB NAMES]')
    print(f'      {blue}[24] {dark_violet}AUTO SET PFP              {white}- {green}[RANDOM]')
    print(f'      {blue}[25] {dark_violet}CREATE FILE               {white}- {green}[RANDOM]')
    print(f'      {blue}[26] {dark_violet}RENEW                     {white}- {green}[RANDOM]')
    print(f'      {blue}[27] {dark_violet}RENEW SESSION             {white}- {green}[RANDOM]')
    print(f'      {green}[28] {red}REMOVE DUPLICATES           {white}- {green}[ACCURATE]')
    print(f'      {green}[29] {red}AUTO ADD FRIEND OF ACCOUNTS {white}- {green}[ACCURATE]')
    print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
    print(f'                      {green}ACCOUNT CHECKER 🔎                               ')
    print()
    print(f'      {blue}[30] {dark_violet}ACCOUNT CHECKER         {white}- {red}[ACCURATE]')
    print(f'      {blue}[31] {dark_violet}VALIDATE TOKENS         {white}- {red}[ACCURATE]')
    print(f'      {blue}[32] {dark_violet}REEDEM ACCOUNTS         {white}- {red}[ACCURATE]')
    print(f'      {blue}[33] {dark_violet}AUTO SHARE              {white}- {red}[VERSION 1.0 / MAX SPEED]')
    print(f'      {blue}[34] {dark_violet}AUTO SHARE              {white}- {red}[VERSION 2.0 / MAX SPEED]')
    print(f'      {blue}[35] {dark_violet}AUTO SHARE              {white}- {red}VERSION 3.0 / MAX SPEED]')
    print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
    print(f'                         {green}OTHER PLATFORM EXTENSION 🚀                                 ')
    print(f'      {blue}[36]  {dark_violet}AUTO TIKTOK FOLLOWERS              {white}- {red}[LIMITED⚡]')
    print(f'      {blue}[37]  {dark_violet}AUTO AUTO VIEWS TIKTOK             {white}- {green}[UNLIMITED⚡]')
    print(f'      {blue}[38]  {dark_violet}AUTO REACT INSTAGRAM POST          {white}- {red}[LIMITED⚡]')
    print(f'{dark_violet}───────────────────────────────────────────────────────────────[0m')
    choose = input(f'{green}INPUT >> ')
    if choose == '1':
        extraction()
    if choose == '2':
        perform_reaction_fast()
    if choose == '3':
        perform_reaction_fast()
    if choose == '4':
        perform_reaction_fast()
    if choose == '5':
        perform_reaction_fast()
    if choose == '6':
        auto_follow_fast()
    if choose == '7':
        auto_unfollow_fast()
    if choose == '8':
        perform_reaction_fast()
    if choose == '9':
        perform_comment_fast()
    if choose == '10':
        followOrLike()
    if choose == '11':
        tiradaChoy()
    if choose == '12':
        shar()
    if choose == '13':
        comment_react()
    if choose == '14':
        uncomment_react()
    if choose == '15':
        reply()
    if choose == '16':
        AutoReact()
    if choose == '17':
        live_react()
    if choose == '18':
        perform_reaction_fast()
    if choose == '19':
        perform_group_join()
    if choose == '20':
        unperform_group_join()
    if choose == '21':
        clear_text_files()
    if choose == '23':
        clear_screen()
        banner()
        post_id = input(f'{red} Enter Post ID : ')
        a = get_combined_data(post_id)
        extract_facebook_comments(a)
    if choose == '26':
        renewableToken()
    if choose == '27':
        matic()
    if choose == '35':
        tiktok()
    if choose == '33':
        shareable()
if __name__ == '__main__':
    try:
        generate_and_check_code()
except:
        pass
    else:  # inserted
        pass
        pass
    else:  # inserted
        pass