import re


def esc(s):
    return "".join("\\n" if c == "\n" else ("\\" + c if c in ".^$*+?()[]{}|\\/" else c) for c in s)


def build(tmpl, solved):
    pick = (lambda m: m.group(1)) if solved else (lambda m: m.group(2))
    return re.sub(r"@@(.*?)@@(.*?)@@", pick, tmpl, flags=re.S)


LESSONS = []


def zone(topic, items, xp=50):
    for slug, title, story, goal, tmpl, out in items:
        LESSONS.append(
            {
                "slug": slug,
                "title": title,
                "subtitle": "",
                "topic": topic,
                "order": len(LESSONS) + 1,
                "xp": xp,
                "story_html": "<p>" + story + "</p>",
                "challenge_html": goal,
                "starter_code": build(tmpl, False),
                "solution_code": build(tmpl, True),
                "check_pattern": "(" + esc(out) + ")",
                "placeholder_value": "",
                "success_message": "Objective complete: " + title,
            }
        )


zone(
    "Python Primer",
    [
        (
            "py-print",
            "Print Output",
            "Programs talk to the world with print(). Whatever is inside the quotes shows on screen.",
            "Make the program print <strong>ACCESS GRANTED</strong>.",
            r"""print("@@ACCESS GRANTED@@hello@@")""",
            "ACCESS GRANTED",
        ),
        (
            "py-variables",
            "Variables",
            "A variable is a labeled box that stores a value.",
            "Put the name <strong>Neo</strong> inside the box <code>hacker</code>.",
            r"""hacker = "@@Neo@@@@"
print(hacker)""",
            "Neo",
        ),
        (
            "py-fstrings",
            "f-Strings",
            "An f-string mixes variables into text using curly braces.",
            "Print <strong>Neo is level 7</strong> using an f-string.",
            r"""user = "Neo"
level = 7
print(@@f"{user} is level {level}"@@"TODO"@@)""",
            "Neo is level 7",
        ),
        (
            "py-strings",
            "String Tools",
            "Strings have helpers: <code>.upper()</code> shouts and <code>len()</code> counts characters.",
            "Print the word in capitals, then its length.",
            r"""word = "firewall"
print(@@word.upper()@@word@@, @@len(word)@@0@@)""",
            "FIREWALL 8",
        ),
        (
            "py-lists",
            "Lists",
            "A list holds many items in order. <code>.append()</code> adds one at the end.",
            "Add <strong>burp</strong> to the tools list.",
            r"""tools = ["nmap", "wireshark"]
@@tools.append("burp")@@pass@@
print(tools)""",
            "['nmap', 'wireshark', 'burp']",
        ),
        (
            "py-loops",
            "Loops",
            "A <code>for</code> loop repeats code for every item.",
            "Add up every port so the total is <strong>545</strong>.",
            r"""total = 0
for port in [80, 443, 22]:
    @@total += port@@pass@@
print(total)""",
            "545",
        ),
        (
            "py-if",
            "If / Else",
            "<code>if</code> lets code choose a path.",
            "Print <strong>ADULT</strong> when age is 18 or more, otherwise <strong>MINOR</strong>.",
            r"""age = 20
@@if age >= 18:
    print("ADULT")
else:
    print("MINOR")@@print("TODO")@@""",
            "ADULT",
        ),
        (
            "py-dicts",
            "Dictionaries",
            "A dictionary stores key and value pairs, like a labeled phonebook.",
            "Change the role of the user to <strong>admin</strong>.",
            r"""user = {"name": "Neo", "role": "guest"}
@@user["role"] = "admin"@@pass@@
print(user["role"])""",
            "admin",
        ),
        (
            "py-functions",
            "Functions",
            "A function is a reusable mini program. <code>return</code> sends back a result.",
            "Make <code>double</code> return n times 2.",
            r"""def double(n):
    return @@n * 2@@0@@

print(double(21))""",
            "42",
        ),
    ],
)

zone(
    "Basics",
    [
        (
            "cia-triad",
            "The CIA Triad",
            "Every defender protects three walls: Confidentiality (secrets stay secret), Integrity (data is not changed) and Availability (systems stay up).",
            "Label each attack with the wall it breaks: <strong>C</strong>, <strong>I</strong> or <strong>A</strong>.",
            r"""print("Stolen diary:", "@@C@@A@@")
print("Edited marks:", "@@I@@A@@")
print("Website down:", "@@A@@C@@")""",
            "Stolen diary: C\nEdited marks: I\nWebsite down: A",
        ),
        (
            "threat-vuln-risk",
            "Threat, Vulnerability, Risk",
            "A <em>vulnerability</em> is a weakness, a <em>threat</em> is someone or something that can exploit it, and <em>risk</em> is the chance of harm.",
            "Fix the three labels.",
            r"""print("Unpatched server:", "@@vulnerability@@threat@@")
print("Hacker group:", "@@threat@@vulnerability@@")
print("Chance of a breach:", "@@risk@@threat@@")""",
            "Unpatched server: vulnerability\nHacker group: threat\nChance of a breach: risk",
        ),
        (
            "malware-types",
            "Malware Types",
            "Malware is software built to harm. Worms spread alone, ransomware locks files for money, trojans pretend to be useful.",
            "Match each behavior to its malware type.",
            r"""print("Self-spreading:", "@@worm@@virus@@")
print("Locks files for money:", "@@ransomware@@spyware@@")
print("Fake useful app:", "@@trojan@@worm@@")""",
            "Self-spreading: worm\nLocks files for money: ransomware\nFake useful app: trojan",
        ),
        (
            "aaa",
            "Authentication and Authorization",
            "Authentication proves who you are, authorization decides what you may do, accounting records what you did.",
            "Match the three words.",
            r"""print("Proving who you are:", "@@authentication@@authorization@@")
print("What you may do:", "@@authorization@@accounting@@")
print("Logging what you did:", "@@accounting@@authentication@@")""",
            "Proving who you are: authentication\nWhat you may do: authorization\nLogging what you did: accounting",
        ),
        (
            "password-strength",
            "Password Strength",
            "Long passwords with mixed characters are hard to guess. A scoring function can warn users early.",
            "Add the missing rule: +1 point for an uppercase letter.",
            r"""def strength(pw):
    score = 0
    if len(pw) >= 12:
        score += 1
    if any(c.isdigit() for c in pw):
        score += 1
    @@if any(c.isupper() for c in pw):
        score += 1@@pass@@
    return score

print("Score:", strength("Tr0ub4dor&3x"))""",
            "Score: 3",
        ),
        (
            "mfa",
            "Multi-Factor Authentication",
            "MFA asks for two proofs: something you know (password) and something you have (a code). Both must pass.",
            "Make <code>login</code> require both checks.",
            r"""def login(password_ok, otp_ok):
    return @@password_ok and otp_ok@@password_ok@@

print(login(True, False), login(True, True))""",
            "False True",
        ),
        (
            "phishing-detector",
            "Phishing Detector",
            "Phishing tricks people with fake links. Real sites use https, and an @ inside a link is a red flag.",
            "Return <strong>True</strong> when the link does not start with https://.",
            r"""def is_phishing(url):
    if "@" in url:
        return True
    @@return not url.startswith("https://")@@return False@@

print("Verdict:", is_phishing("http://paypa1-login.com"))""",
            "Verdict: True",
        ),
        (
            "least-privilege",
            "Least Privilege",
            "Give every user only the permissions they need and nothing more. An intern should never delete data.",
            "Make <code>can</code> check the role's permission list.",
            r"""roles = {"intern": ["read"], "admin": ["read", "write", "delete"]}

def can(role, action):
    return @@action in roles[role]@@True@@

print(can("intern", "delete"), can("admin", "delete"))""",
            "False True",
        ),
        (
            "defense-in-depth",
            "Defense in Depth",
            "Use many layers. An attacker breaches you only if every layer fails at the same time.",
            "A breach needs <strong>all</strong> layers to fail.",
            r"""failed = {"firewall": False, "antivirus": False, "backups": True}

def breached(failed):
    return @@all(failed.values())@@any(failed.values())@@

print(breached(failed))""",
            "False",
        ),
        (
            "patching",
            "Patch Management",
            "Old software has known bugs that attackers love. Compare installed versions with the latest ones.",
            "List the outdated packages.",
            r"""have = {"openssl": "1.0.1", "nginx": "1.24"}
latest = {"openssl": "3.0", "nginx": "1.24"}
print([n for n in have if @@have[n] != latest[n]@@False@@])""",
            "['openssl']",
        ),
    ],
)

zone(
    "Network",
    [
        (
            "ip-private",
            "IP Addresses",
            "Private networks use ranges like 10.x.x.x and 192.168.x.x. Public internet addresses are different.",
            "Return True for private addresses.",
            r"""def is_private(ip):
    return ip.startswith(@@("10.", "192.168.")@@"8.")@@)

print(is_private("192.168.1.5"), is_private("8.8.8.8"))""",
            "True False",
        ),
        (
            "open-ports",
            "Open Ports",
            "Ports are numbered doors. 21, 23, 445 and 3389 are dangerous when left open.",
            "Return the sorted risky ports found.",
            r"""def risky(ports):
    bad = {21, 23, 445, 3389}
    @@return sorted(p for p in ports if p in bad)@@return []@@

print("Risky:", risky([80, 23, 443, 21]))""",
            "Risky: [21, 23]",
        ),
        (
            "port-names",
            "Port Names",
            "Well known ports map to services: 22 is SSH, 80 is HTTP, 443 is HTTPS.",
            "Print the service running on port 443.",
            r"""services = {22: "SSH", 80: "HTTP", 443: "HTTPS"}
print(services[@@443@@80@@])""",
            "HTTPS",
        ),
        (
            "firewall-rules",
            "Firewall Rules",
            "A firewall is a gate guard with a list. Allowed guests pass, everyone else is blocked.",
            "Return BLOCK for any IP not in the allowed set.",
            r"""allowed = {"10.0.0.5", "10.0.0.6"}

def firewall(ip):
    return "ALLOW" @@if ip in allowed else "BLOCK"@@@@

print(firewall("10.0.0.5"), firewall("8.8.8.8"))""",
            "ALLOW BLOCK",
        ),
        (
            "dns-domain",
            "DNS and Domains",
            "DNS turns names into addresses. Attackers hide behind look-alike domains, so always read the real domain.",
            "Extract the domain from the URL (it is part number 2 after splitting on /).",
            r"""url = "https://login.evil.test/account"
domain = @@url.split("/")[2]@@url.split("/")[0]@@
print(domain)""",
            "login.evil.test",
        ),
        (
            "http-status",
            "HTTP Status Codes",
            "Servers answer with codes: 200 means OK, 403 means forbidden, 404 means not found.",
            "Teach the function about 403.",
            r"""def meaning(code):
    if code == 200:
        return "OK"
    @@if code == 403:
        return "FORBIDDEN"
    @@@@return "OTHER"

print(meaning(200), meaning(403))""",
            "OK FORBIDDEN",
        ),
        (
            "packet-parse",
            "Reading a Packet",
            "Network tools log packets as text. Split it into fields to understand the traffic.",
            "Print the PORT field.",
            r"""packet = "SRC=10.0.0.5 DST=8.8.8.8 PORT=443"
fields = dict(part.split("=") for part in packet.split())
print(fields[@@"PORT"@@"SRC"@@])""",
            "443",
        ),
        (
            "port-scan",
            "Port Scanner",
            "A scanner tries ports and reports which are open. Here the open set is already known.",
            "Fix the status so open ports say open.",
            r"""open_ports = {22, 80}
for port in [21, 22, 80, 443]:
    status = "open" if port @@in@@not in@@ open_ports else "closed"
    print(port, status)""",
            "21 closed\n22 open\n80 open\n443 closed",
        ),
    ],
)

zone(
    "Cryptography",
    [
        (
            "base64-trap",
            "Base64 Is Not Encryption",
            "Base64 only encodes data. Anyone can decode it, no key needed.",
            "Decode the secret.",
            r"""import base64
secret = "c2VjcmV0"
print(@@base64.b64decode(secret).decode()@@secret@@)""",
            "secret",
        ),
        (
            "hex-encoding",
            "Hex Encoding",
            "Bytes are often shown in hexadecimal. Two hex digits make one byte.",
            "Print the hex of the word hack.",
            r"""print(@@"hack".encode().hex()@@"hack"@@)""",
            "6861636b",
        ),
        (
            "caesar-cipher",
            "Caesar Cipher",
            "Shift every letter by a fixed number. Easy to break, perfect for learning.",
            "Shift each letter and wrap around with % 26.",
            r"""def caesar(text, shift):
    out = ""
    for ch in text:
        if ch.isalpha():
            base = ord("a") if ch.islower() else ord("A")
            @@out += chr((ord(ch) - base + shift) % 26 + base)@@out += ch@@
        else:
            out += ch
    return out

print(caesar("Hello, World!", 3))""",
            "Khoor, Zruog!",
        ),
        (
            "caesar-brute",
            "Breaking Caesar",
            "Only 26 shifts exist, so attackers just try them all. A decrypted guess is right when it becomes a real word.",
            "Tell the program which words are real: <strong>attack</strong> and <strong>defend</strong>. Then it will find the shift.",
            r"""def decrypt(text, n):
    return "".join(chr((ord(c) - 97 - n) % 26 + 97) for c in text)

@@words = ["attack", "defend"]@@words = []@@
cipher = "dwwdfn"
for n in range(26):
    if decrypt(cipher, n) in words:
        print("shift", n)""",
            "shift 3",
        ),
        (
            "xor-cipher",
            "XOR Cipher",
            "XOR with a key scrambles data, and XOR with the same key unscrambles it.",
            "Decrypt by XOR-ing with the key again.",
            r"""key = 42
enc = [ord(c) ^ key for c in "hi"]
dec = [b @@^ key@@+ key@@ for b in enc]
print("".join(chr(b) for b in dec))""",
            "hi",
        ),
        (
            "hashing",
            "Hashing",
            "A hash is a one-way fingerprint. Websites store hashes, not passwords.",
            "Return the SHA-256 hex digest.",
            r"""import hashlib

def sha(text):
    return @@hashlib.sha256(text.encode()).hexdigest()@@""@@

print(sha("hello")[:16])""",
            "2cf24dba5fb0a30e",
        ),
        (
            "salting",
            "Salting",
            "A salt is random text added before hashing so equal passwords get different hashes.",
            "Hash the salt plus the password.",
            r"""import hashlib

def hash_pw(pw, salt):
    return hashlib.sha256((@@salt + pw@@pw@@).encode()).hexdigest()[:8]

print(hash_pw("pass", "A1") != hash_pw("pass", "B2"))""",
            "True",
        ),
        (
            "verify-password",
            "Verifying Logins",
            "To check a login, hash the guess and compare it with the stored hash.",
            "Compare the hashes.",
            r"""import hashlib
stored = hashlib.sha256(b"hunter2").hexdigest()

def check(pw):
    return @@hashlib.sha256(pw.encode()).hexdigest() == stored@@False@@

print(check("hunter2"), check("123456"))""",
            "True False",
        ),
        (
            "keyspace",
            "Why Length Wins",
            "Every extra character multiplies the number of guesses. Length beats cleverness.",
            "Count lowercase-only passwords: 26 choices per character.",
            r"""def combos(length):
    return @@26 ** length@@length * 26@@

print(combos(4))""",
            "456976",
        ),
    ],
)

zone(
    "Steganography",
    [
        (
            "stego-bits",
            "Bits and Bytes",
            "Steganography hides secrets inside ordinary files. Everything in a computer is bits, so first learn to see a letter as 8 bits.",
            "Print the 8-bit binary of the letter A.",
            r"""print(format(@@ord("A")@@0@@, "08b"))""",
            "01000001",
        ),
        (
            "stego-lsb",
            "The Least Significant Bit",
            "Changing the last bit of a number changes it by at most 1, which no eye or ear can notice. This is LSB steganography.",
            "Hide the bit inside value by replacing its last bit.",
            r"""value = 200
bit = 1
stego = @@(value & ~1) | bit@@value@@
print(stego)""",
            "201",
        ),
        (
            "stego-read",
            "Reading Hidden Bits",
            "To read a hidden bit, look at the last bit of each number with <code>&amp; 1</code>.",
            "Read the last bit of every value.",
            r"""pixels = [201, 200, 255, 254]
print([@@v & 1@@v@@ for v in pixels])""",
            "[1, 0, 1, 0]",
        ),
        (
            "img-capacity",
            "Image Capacity",
            "A pixel has 3 color channels (R, G, B). One hidden bit per channel gives a carrier size limit.",
            "How many bytes can a 100 x 50 image hide (1 bit per channel, 8 bits per byte)?",
            r"""width, height = 100, 50
print(@@width * height * 3 // 8@@0@@, "bytes can hide")""",
            "1875 bytes can hide",
        ),
        (
            "img-embed",
            "Hiding in an Image",
            "An image is a grid of (R, G, B) pixels. Hide one bit in the red channel of each pixel.",
            "Replace the last bit of red with the secret bit.",
            r"""def embed(pixels, bits):
    out = []
    for (r, g, b), bit in zip(pixels, bits):
        out.append((@@(r & ~1) | bit@@r@@, g, b))
    return out

img = [(100, 5, 9), (101, 6, 8), (102, 7, 7), (103, 8, 6)]
print([p[0] for p in embed(img, [1, 0, 1, 1])])""",
            "[101, 100, 103, 103]",
        ),
        (
            "img-extract",
            "Extracting from an Image",
            "The receiver reads the last bit of red from every pixel to rebuild the secret.",
            "Return the last bit of red for each pixel.",
            r"""def extract(pixels):
    return [@@r & 1@@r@@ for (r, g, b) in pixels]

img = [(101, 0, 0), (100, 0, 0), (103, 0, 0), (103, 0, 0)]
print(extract(img))""",
            "[1, 0, 1, 1]",
        ),
        (
            "img-message",
            "Bits to Text",
            "Hidden bits are grouped in 8s to rebuild letters.",
            "Walk through the bit string 8 bits at a time.",
            r"""bits = "0100100001001001"
chars = [chr(int(bits[i:i + 8], 2)) for i in range(0, len(bits), @@8@@1@@)]
print("".join(chars))""",
            "HI",
        ),
        (
            "wav-basics",
            "Audio Files",
            "A WAV file stores sound as a long list of samples. Duration is frames divided by frame rate.",
            "Print the length in seconds.",
            r"""import io, wave
buf = io.BytesIO()
with wave.open(buf, "wb") as w:
    w.setnchannels(1)
    w.setsampwidth(2)
    w.setframerate(8000)
    w.writeframes(bytes(2 * 8000))
buf.seek(0)
with wave.open(buf) as w:
    print(w.getnframes() @@/ w.getframerate()@@@@, "second")""",
            "1.0 second",
        ),
        (
            "audio-hide",
            "Hiding in Audio",
            "Audio samples are numbers too. Changing the last bit of a sample is inaudible.",
            "Put each secret bit into the last bit of a sample.",
            r"""def hide(samples, bits):
    return [@@(s & ~1) | b@@s@@ for s, b in zip(samples, bits)]

audio = [1200, -340, 877, 15, -902, 64, 31, -7]
stego = hide(audio, [1, 0, 1, 1, 0, 0, 1, 0])
print([s & 1 for s in stego])
print(max(abs(a - b) for a, b in zip(audio, stego)))""",
            "[1, 0, 1, 1, 0, 0, 1, 0]\n1",
        ),
        (
            "audio-extract",
            "Extracting from Audio",
            "Collect the last bit of every sample, then group by 8 to read the message.",
            "Take the last bit of each sample.",
            r"""bits_str = "0100111101001011"
audio = [2000 + int(b) for b in bits_str]
found = "".join(str(@@s & 1@@s@@) for s in audio)
print("".join(chr(int(found[i:i + 8], 2)) for i in range(0, 16, 8)))""",
            "OK",
        ),
        (
            "stego-detect",
            "Spotting Hidden Data",
            "In clean files the last bits look random. Defenders measure the share of 1s in the last bits to spot tampering.",
            "Return the fraction of samples whose last bit is 1.",
            r"""def ones_ratio(samples):
    return @@sum(s & 1 for s in samples) / len(samples)@@0@@

print(ones_ratio([2, 4, 6, 8]), ones_ratio([3, 4, 7, 9]))""",
            "0.0 0.75",
        ),
    ],
)

zone(
    "Ethical Hacking",
    [
        (
            "scope-check",
            "Stay In Scope",
            "Ethical hackers always have written permission and a clear scope. Outside the scope you are a criminal.",
            "Refuse any target outside scope: return <strong>OUT OF SCOPE</strong> when the target is not in the scope list.",
            r"""scope = ["10.0.0.5"]

def scan(target):
    @@if target not in scope:
        return "OUT OF SCOPE"
    @@# TODO:
    @@return "SCANNING " + target

print(scan("10.0.0.5"), "|", scan("8.8.8.8"))""",
            "SCANNING 10.0.0.5 | OUT OF SCOPE",
        ),
        (
            "banner-grab",
            "Banner Grabbing",
            "Services announce their software and version. Old versions have known exploits.",
            "Print only the version number.",
            r"""banner = "SSH-2.0-OpenSSH_7.2"
print(banner.split("_")[@@1@@0@@])""",
            "7.2",
        ),
        (
            "wordlist-attack",
            "Dictionary Attack",
            "Weak passwords fall to a list of common words. This is why you must never reuse simple passwords.",
            "Find the word whose hash matches the target.",
            r"""import hashlib
target = hashlib.md5(b"dragon").hexdigest()
for word in ["admin", "dragon", "qwerty"]:
    if hashlib.md5(word.encode()).hexdigest() @@==@@!=@@ target:
        print("cracked:", word)""",
            "cracked: dragon",
        ),
        (
            "sqli-detect",
            "Spotting SQL Injection",
            "Attackers type SQL into forms, like <code>' OR 1=1 --</code>. Spot the tell-tale characters.",
            "Flag text with a quote or double dash.",
            r"""def suspicious(text):
    return @@"'" in text or "--" in text@@False@@

print(suspicious("neo"), suspicious("' OR 1=1 --"))""",
            "False True",
        ),
        (
            "sqli-safe",
            "Stopping SQL Injection",
            "Never glue user text into a query. Use a placeholder and pass the value separately.",
            "Use a ? placeholder. The attack should now find 0 users.",
            r"""import sqlite3
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE users(name TEXT)")
db.execute("INSERT INTO users VALUES ('neo')")
evil = "x' OR '1'='1"
rows = db.execute(@@"SELECT * FROM users WHERE name = ?", (evil,)@@f"SELECT * FROM users WHERE name = '{evil}'"@@).fetchall()
print(len(rows))""",
            "0",
        ),
        (
            "xss-escape",
            "Stopping XSS",
            "Cross-site scripting runs attacker code in other users' browsers. Escape text before showing it.",
            "Escape the comment.",
            r"""import html
comment = "<script>alert(1)</script>"
print(@@html.escape(comment)@@comment@@)""",
            "&lt;script&gt;alert(1)&lt;/script&gt;",
        ),
    ],
)

zone(
    "Threat Analysis",
    [
        (
            "brute-force-logs",
            "Brute Force Hunter",
            "Many FAIL lines from one IP means someone is guessing passwords. Count them.",
            "Count failures per IP.",
            r"""logs = ["FAIL 1.1.1.1", "OK 2.2.2.2", "FAIL 1.1.1.1", "FAIL 1.1.1.1"]
counts = {}
for line in logs:
    status, ip = line.split()
    if status == "FAIL":
        @@counts[ip] = counts.get(ip, 0) + 1@@pass@@
print([ip for ip in counts if counts[ip] >= 3])""",
            "['1.1.1.1']",
        ),
        (
            "risk-score",
            "Risk Score",
            "Risk equals likelihood times impact. A rare disaster can matter as much as a common nuisance.",
            "Fix the formula bug.",
            r"""def risk(likelihood, impact):
    score = likelihood @@*@@+@@ impact
    return "HIGH" if score >= 15 else "LOW"

print(risk(3, 4), risk(5, 5))""",
            "LOW HIGH",
        ),
        (
            "ioc-match",
            "Indicators of Compromise",
            "An IOC is a known bad sign, like a malicious IP. Compare your traffic against the list.",
            "Keep only the bad IPs.",
            r"""bad_ips = {"6.6.6.6", "9.9.9.9"}
traffic = ["1.1.1.1", "6.6.6.6", "8.8.8.8", "9.9.9.9"]
print([ip for ip in traffic if ip @@in@@not in@@ bad_ips])""",
            "['6.6.6.6', '9.9.9.9']",
        ),
        (
            "log-timeline",
            "Building a Timeline",
            "Investigators sort events by time to see what happened first.",
            "Sort the events.",
            r"""events = [("12:05", "login"), ("12:01", "scan"), ("12:03", "exploit")]
for time, what in @@sorted(events)@@events@@:
    print(time, what)""",
            "12:01 scan\n12:03 exploit\n12:05 login",
        ),
        (
            "anomaly",
            "Spotting Anomalies",
            "Normal traffic is steady. A value far above average is suspicious.",
            "Flag values above twice the average.",
            r"""traffic = [10, 12, 11, 90, 9]
avg = sum(traffic) / len(traffic)
print([t for t in traffic if t @@>@@<@@ 2 * avg])""",
            "[90]",
        ),
    ],
)

zone(
    "Incident Response",
    [
        (
            "ir-playbook",
            "The Playbook",
            "When an attack hits, panic is the real enemy. Follow the six phases in order.",
            "Put the phases in the right order.",
            r"""steps = ["Containment", "Recovery", "Preparation", "Eradication", "Identification", "Lessons Learned"]
@@steps = ["Preparation", "Identification", "Containment", "Eradication", "Recovery", "Lessons Learned"]@@pass@@
print(" > ".join(steps))""",
            "Preparation > Identification > Containment > Eradication > Recovery > Lessons Learned",
        ),
        (
            "severity",
            "Rating Severity",
            "Responders rate every incident so the worst ones get attention first.",
            "Add the medium level for more than 100 users.",
            r"""def severity(users, leaked):
    if leaked:
        return "high"
    @@if users > 100:
        return "medium"
    @@@@return "low"

print(severity(5, True), severity(500, False), severity(5, False))""",
            "high medium low",
        ),
        (
            "contain-hosts",
            "Containment",
            "Containment stops the spread: isolate infected machines from the network.",
            "List the machines to isolate.",
            r"""hosts = {"pc1": "clean", "pc2": "infected", "pc3": "infected"}
isolated = [name for name, state in hosts.items() if @@state == "infected"@@False@@]
print(isolated)""",
            "['pc2', 'pc3']",
        ),
        (
            "incident-report",
            "Incident Report",
            "Every incident ends with a clear report so the team learns from it.",
            "Print exactly this line using an f-string and the dictionary values: <strong>INCIDENT #7: phishing (12 users)</strong>",
            r"""incident = {"id": 7, "type": "phishing", "users": 12}
print(@@f"INCIDENT #{incident['id']}: {incident['type']} ({incident['users']} users)"@@"TODO"@@)""",
            "INCIDENT #7: phishing (12 users)",
        ),
    ],
)

zone(
    "Mini Projects",
    [
        (
            "proj-vault-auditor",
            "Project 1: Password Vault Auditor",
            "Build a tool that scans a password vault and reports weak entries.",
            "Flag passwords that are common or shorter than 8 characters.",
            r"""vault = {"gmail": "123456", "bank": "Tr0ub4dor&3x", "shop": "password"}
weak = {"123456", "password", "qwerty"}

def audit(vault):
    return [site for site, pw in vault.items() if @@pw in weak or len(pw) < 8@@False@@]

print("Weak accounts:", audit(vault))""",
            "Weak accounts: ['gmail', 'shop']",
        ),
        (
            "proj-scan-report",
            "Project 2: Port Scan Report",
            "Turn raw scan results into a clean report for your team.",
            "Tag open risky ports as RISKY, other open ports as OK.",
            r"""scan = {21: "open", 22: "open", 80: "closed", 3389: "open"}
risky = {21, 23, 3389}

def report(scan):
    lines = []
    for port, state in scan.items():
        if state == "open":
            tag = @@"RISKY" if port in risky else "OK"@@"OK"@@
            lines.append(f"{port}: {tag}")
    return lines

print("\n".join(report(scan)))""",
            "21: RISKY\n22: OK\n3389: RISKY",
        ),
        (
            "proj-stego-messenger",
            "Project 3: Stego Messenger",
            "Combine everything from the Ghost Layer: hide a secret text inside image pixels and reveal it again.",
            "Finish <code>hide</code> so the red channel carries the message.",
            r"""def to_bits(text):
    return [int(b) for ch in text for b in format(ord(ch), "08b")]

def hide(pixels, text):
    bits = to_bits(text)
    return [(@@(r & ~1) | bit@@r@@, g, b) for (r, g, b), bit in zip(pixels, bits)]

def reveal(pixels):
    bits = "".join(str(r & 1) for r, g, b in pixels)
    return "".join(chr(int(bits[i:i + 8], 2)) for i in range(0, len(bits), 8))

img = [(120 + i, 50, 50) for i in range(16)]
print(reveal(hide(img, "Hi")))""",
            "Hi",
        ),
        (
            "proj-log-analyzer",
            "Project 4: Log Analyzer",
            "Build a mini SIEM that reads login logs and names the attackers.",
            "Count the failures per IP, then report IPs with 3 or more. Keep the print line unchanged.",
            r"""logs = ["FAIL admin 1.1.1.1", "OK neo 2.2.2.2", "FAIL admin 1.1.1.1", "FAIL root 3.3.3.3", "FAIL admin 1.1.1.1"]

def analyze(logs):
    fails = {}
    for line in logs:
        status, user, ip = line.split()
        if status == "FAIL":
            fails[ip] = @@fails.get(ip, 0) + 1@@1@@
    return [ip for ip, n in fails.items() if n >= 3]

print("Attackers:", analyze(logs))""",
            "Attackers: ['1.1.1.1']",
        ),
        (
            "proj-phishing-scorer",
            "Project 5: Phishing Scorer",
            "Score links by how suspicious they look: no https, an @ sign, many dashes.",
            "Add the dash rule: +1 point for 2 or more dashes.",
            r"""def score(url):
    points = 0
    if not url.startswith("https://"):
        points += 1
    if "@" in url:
        points += 2
    @@if url.count("-") >= 2:
        points += 1
    @@@@return points

print(score("http://paypal-secure-login.com"), score("https://github.com"))""",
            "2 0",
        ),
        (
            "proj-mini-auditor",
            "Project 6: Final Boss, The Mini Auditor",
            "The capstone. Build a security auditor that inspects a server configuration and lists every problem.",
            "Add the three missing checks and use these exact finding names, in this order: <strong>weak password</strong>, <strong>telnet open</strong> (port 23), <strong>weak hashing</strong> (md5), <strong>no backups</strong>. Keep the print line unchanged.",
            r"""config = {"password": "admin", "ports": [23, 443], "hash": "md5", "backups": False}

def audit(c):
    found = []
    if len(c["password"]) < 12:
        found.append("weak password")
    @@if 23 in c["ports"]:
        found.append("telnet open")
    if c["hash"] == "md5":
        found.append("weak hashing")
    if not c["backups"]:
        found.append("no backups")
    @@@@return found

print("Findings:", audit(config))""",
            "Findings: ['weak password', 'telnet open', 'weak hashing', 'no backups']",
        ),
    ],
    xp=100,
)


def _t(slug, codename, icon, fx, chars, host, file, hud):
    return {
        "slug": slug,
        "codename": codename,
        "icon": icon,
        "fx": fx,
        "chars": chars,
        "host": host,
        "file": file,
        "hud": hud,
    } # type: ignore


THEMES = {
    "Python Primer": _t(
        "python-primer",
        "CODE LAB",
        "🐍",
        "rain",
        "{}[]()<>=:;#",
        "codelab",
        "lab.py",
        ["LANGUAGE: PYTHON", "RUNS IN: YOUR BROWSER", "GOAL: LEARN THE TOOLS"],
    ),
    "Basics": _t(
        "basics",
        "BOOT CAMP",
        "💾",
        "rain",
        "01",
        "bootcamp",
        "mission.py",
        ["SYSTEM: ONLINE", "THREAT LEVEL: LOW", "OBJECTIVE: LEARN THE BASICS"],
    ),
    "Network": _t(
        "network",
        "NET-GRID",
        "📡",
        "network",
        "",
        "netgrid",
        "portscan.py",
        ["TARGET: 10.0.0.0/24", "HOSTS UP: 12", "PACKETS: FLOWING"],
    ),
    "Cryptography": _t(
        "cryptography",
        "CIPHER VAULT",
        "🔐",
        "rain",
        "0123456789ABCDEF",
        "vault",
        "cipher.py",
        ["ALGO: AES-256", "KEYSPACE: 2^256", "STATUS: ENCRYPTED"],
    ),
    "Steganography": _t(
        "steganography",
        "GHOST LAYER",
        "🖼️",
        "noise",
        "",
        "ghost",
        "stego.py",
        ["CARRIER: IMAGE + AUDIO", "PAYLOAD: HIDDEN", "LSB: ACTIVE"],
    ),
    "Ethical Hacking": _t(
        "ethical-hacking",
        "RED TEAM",
        "🎯",
        "rain",
        "ABCDEFGHIJKLMNOPQRSTUVWXYZ#@$%&",
        "redteam",
        "exploit.py",
        ["SCOPE: SIGNED", "RULES OF ENGAGEMENT: ON", "MODE: AUTHORIZED ONLY"],
    ),
    "Threat Analysis": _t(
        "threat-analysis",
        "SOC RADAR",
        "🛰️",
        "radar",
        "",
        "soc",
        "analyze.py",
        ["ALERTS: 3 NEW", "SOURCE: SYSLOG", "TRIAGE: ACTIVE"],
    ),
    "Incident Response": _t(
        "incident-response",
        "WAR ROOM",
        "🚨",
        "pulse",
        "",
        "warroom",
        "respond.py",
        ["INCIDENT: OPEN", "SEVERITY: HIGH", "CLOCK: TICKING"],
    ),
    "Mini Projects": _t(
        "projects",
        "BOSS RUSH",
        "🧰",
        "network",
        "",
        "bossrush",
        "project.py",
        ["PROJECTS: 6", "REWARD: 100 XP EACH", "MODE: BUILD"],
    ),
}

RANKS = [
    "SCRIPT KIDDIE",
    "CODE CADET",
    "PACKET SNIFFER",
    "PORT SCANNER",
    "CIPHER BREAKER",
    "GHOST WRITER",
    "RED TEAMER",
    "THREAT HUNTER",
    "FIREWALL KNIGHT",
    "ELITE DEFENDER",
]

LESSONS.sort(key=lambda l: l["order"])


def get_lesson(slug):
    return next((l for l in LESSONS if l["slug"] == slug), None)


def is_playable(lesson):
    return bool(lesson.get("starter_code"))


def next_slug(slug):
    idx = next((i for i, l in enumerate(LESSONS) if l["slug"] == slug), None)
    if idx is None or idx + 1 >= len(LESSONS):
        return None
    return LESSONS[idx + 1]["slug"]


def continue_slug(completed_slugs):
    for l in LESSONS:
        if l["slug"] not in completed_slugs:
            return l["slug"]
    return LESSONS[0]["slug"]


def is_unlocked(lesson, completed_slugs):
    for l in LESSONS:
        if l["order"] >= lesson["order"]:
            break
        if is_playable(l) and l["slug"] not in completed_slugs:
            return False
    return True
