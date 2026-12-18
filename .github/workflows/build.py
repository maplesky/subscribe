# 依赖库
import re
import base64
import countryflag

from curl_cffi import requests

# 复用连接
session = requests.Session( impersonate = "chrome" )

# 数据来源
basic = session.get("https://google.sosorg.nyc.mn/sub?uuid=00000000-0000-4000-8000-000000000000&host=example.com",  timeout = 15 )

# 转换数据
if basic.status_code == 200:
    # 解码数据
    raw = basic.text.strip()
    if raw.startswith("vless://"):
        decode = raw
    else:
        raw += "=" * (-len(raw) % 4)
        decode = base64.b64decode(raw).decode("utf-8", errors="ignore")
    
    # 转换数据
    list = []
    regex = re.compile(r"vless://[^@\s]+@([^?#\s]+)[^#\s]*#(\S+)")
    for ip, remark in regex.findall( decode ):
        # 移除字符
        remark = re.sub( r"%F0%9F%90%B2%E2%84%A2%EF%B8%8F%E3%80%90%E5%85%8D%E8%B4%B9%E5%85%B1%E4%BA%AB%E3%80%91", "", remark )

        # 筛选节点
        split = remark.split("#", 1)[-1] if "#" in remark else remark
        if re.match(r"([a-zA-Z]|%E4%B8%AD%E5%9B%BD)", split):
            # 转换国旗
            if re.match(r"[a-zA-Z]{2}", remark ):
                remark = countryflag.getflag( remark )
            else:
                remark = "🇨🇳"
            
            list.append(f"{ip}#{remark}")

    print( list )
