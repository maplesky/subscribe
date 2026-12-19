# 依赖库
import re
import base64
import countryflag

from curl_cffi import requests
from urllib.parse import unquote

# 复用连接
session = requests.Session( impersonate = "chrome" )

# 数据来源
basic = session.get("https://bestcf.pages.dev/tiancheng/all.txt",  timeout = 15 )

# 转换数据
if basic.status_code == 200:
    results = []
    regex = re.compile( r"(?m)^([^\s:#]+):(\d+)#.*?([a-zA-Z]{2}|中国(?:电信|移动|联通|三网))(?:\b|[^\w一-龥]|$)" )
    for ip, port, remark in regex.findall( basic.text ):
        results.append(f"{ip}:{port}#{remark}")
    
    print("\n".join(results))
