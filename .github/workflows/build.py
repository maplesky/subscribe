# 依赖库
import re
import base64
import countryflag

from curl_cffi import requests
from urllib.parse import unquote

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

    # 筛选多余节点
    text = re.sub(r"^.*%E5%AE%98%E6%96%B9.*\n?", "", text, flags=re.MULTILINE)

    # 移除多余字符
    text = text.replace("%F0%9F%90%B2%E2%84%A2%EF%B8%8F%E3%80%90%E5%85%8D%E8%B4%B9%E5%85%B1%E4%BA%AB%E3%80%91", "")
    
    # 转换数据
    list = []
    regex = re.compile(r"vless://[^@\s]+@([^:?#\s]+):(\d+)[^#\s]*#(\S+)")
    for ip, port, remark in regex.findall(text):
        # 转换国旗
        if re.match(r"[a-zA-Z]{2}", remark ):
            remark = countryflag.getflag( remark )
        else:
            remark = f"🇨🇳 { remark }"
        
        # 添加节点信息
        more = session.get(f"https://api.ip.sb/geoip/{ip}",  timeout = 15 )
        if more.status_code == 200:
            more = more.json()
            remark += f" { more.get("organization") } / AS{ more.get("asn") }"

        # 添加列表
        list.append(f"{ip}:{port}#{ unquote( remark ) }\n")

    # 缓存写入文件
    with open("country.txt", "w", encoding="utf-8") as f:
    	f.writelines( list )
