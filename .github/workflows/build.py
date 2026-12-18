# 依赖库
import re
import base64
import countryflag
import geoip2.database

from curl_cffi import requests

# 复用连接
session = requests.Session( impersonate = "chrome" )

# 数据来源
basic = session.get("https://google.sosorg.nyc.mn/sub?uuid=00000000-0000-4000-8000-000000000000&host=example.com",  timeout = 15 )

# 转换数据
if basic.status_code == 200:
    # 解码数据
    text = basic.text.strip()
    if not text.startswith("vless://"):
        text += "=" * (-len( text ) % 4)
        text = base64.b64decode( text ).decode("utf-8", errors="ignore")

    # 筛选残留
    text = re.sub(r"^.*%E5%AE%98%E6%96%B9.*\n?", "", text, flags=re.MULTILINE)

    print( text )
