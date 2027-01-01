import os, subprocess, sys
# 載入 .env
try:
    for line in open('.env', encoding='utf-8'):
        line = line.strip()
        if line and not line.startswith('#') and '=' in line:
            k, v = line.split('=', 1)
            os.environ.setdefault(k.strip(), v.strip())
except FileNotFoundError:
    pass
pw = os.environ.get('BOT_PASSWORD', '')
import base64
open('bot.py.enc','wb').write(base64.b64decode(open('bot.py.enc.b64').read()))
subprocess.run(['openssl', 'enc', '-d', '-aes-256-cbc', '-pbkdf2',
                '-in', 'bot.py.enc', '-out', 'bot.py',
                '-pass', 'pass:' + pw], check=True)
os.execv(sys.executable, [sys.executable, 'bot.py'])
