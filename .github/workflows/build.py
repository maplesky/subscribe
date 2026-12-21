# 依赖库
import re
import countryflag
from curl_cffi import requests
from datetime import datetime, timezone, timedelta

# 临时缓存及时间戳
zone = timezone(timedelta(hours=8))
now = datetime.now( zone )
cache = [ f"# Updated: { now.strftime("%Y-%m-%d %H:%M:%S %z") }\n" ]

# 复用连接
session = requests.Session( impersonate = "chrome" )

# 数据来源
best = session.get("https://bestcf.pages.dev/tiancheng/all.txt",  timeout = 15 )

# 转换数据
if best.status_code == 200:
    regex = re.compile( r"(?m)^([^\s:#]+):(\d+)#.*?(HK|TW|JP|KR|SG|US|DE|中国(?:电信|移动|联通|三网))(?:\b|[^\w一-龥]|$)")
    for ip, port, remark in regex.findall( best.text ):
        if re.search( r"[a-zA-Z]", remark, re.I ):
            more = session.get( f"https://api.vore.top/api/IPdata?ip={ ip }",  timeout = 15 )
            if more.status_code == 200 :
                more = more.json().get("detail")
                remark = f"{ countryflag.getflag( remark ) } { more.get("org") } / { more.get("asn") }"
        else:
            remark = "🇨🇳 " + remark
            
        cache.append(f"{ip}:{port}#{remark}\n")

    print( cache )
        

    # 缓存写入文件
    with open("country.txt", "w", encoding="utf-8") as f:
        f.writelines( cache )
