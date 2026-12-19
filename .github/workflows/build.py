# 依赖库
import re
import base64
import countryflag

from curl_cffi import requests

# 复用连接
session = requests.Session( impersonate = "chrome" )

# 数据来源
basic = session.get("https://bestcf.pages.dev/tiancheng/all.txt",  timeout = 15 )

# 转换数据
if basic.status_code == 200:
    results = []
    regex = re.compile( r"(?m)^([^\s:#]+):(\d+)#.*?(HK|TW|JP|KR|SG|US|DE|中国(?:电信|移动|联通|三网))(?:\b|[^\w一-龥]|$)")
    for ip, port, remark in regex.findall( basic.text ):
        if re.search( r"[a-z]{2}", remark, re.I ):
            more = session.get( f"https://api.vore.top/api/IPdata?ip={ ip }",  timeout = 15 )
            if more.status_code == 200 and :
                more = more.json().get("detail")
                remark = f"{ countryflag.getflag( remark ) } { more.get("org") } / { more.get("asn") }"
        else:
            remark = f"🇨🇳 { remark }"
            
        results.append(f"{ip}:{port}#{remark}")
    
    print("\n".join(results))
