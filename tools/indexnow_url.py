# IndexNow (owner 2026-12-19): after publishing, open the printed link in a browser
# to tell Bing/Yandex/Seznam/Naver about new or changed pages within minutes.
# Usage: python3 tools/indexnow_url.py page1.html page2.html ...
import sys, glob, urllib.parse
KEY = open(glob.glob('[0-9a-f]'*32 + '.txt')[0]).read().strip()
for p in sys.argv[1:]:
    u = 'https://www.angkorlens.com/' + p.lstrip('/')
    print('https://api.indexnow.org/indexnow?' + urllib.parse.urlencode({'url': u, 'key': KEY}))
