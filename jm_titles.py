# -*- coding: utf-8 -*-
"""批量查询标题: python3 jm_titles.py "id1,id2,..." """
import sys
from concurrent.futures import ThreadPoolExecutor
from jmcomic import create_option_by_str

ids = [x.strip() for x in sys.argv[1].split(',') if x.strip()]
print('COUNT', len(ids), flush=True)
opt = create_option_by_str("""
client:
  impl: api
  postman:
    type: curl_cffi
    meta_data:
      impersonate: chrome
  retry_times: 3
log: false
""")
client = opt.new_jm_client()

def q(aid):
    try:
        a = client.get_album_detail(aid)
        return (aid, a.name, a.page_count, a.author)
    except Exception as e:
        return (aid, 'ERR', '0', repr(e)[:40])

with ThreadPoolExecutor(max_workers=6) as ex:
    rows = list(ex.map(q, ids))
for r in rows:
    print('T|' + '|'.join(str(x).replace('|', '/').replace('\n', ' ') for x in r), flush=True)
