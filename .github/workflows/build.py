# 依赖库
import re
import base64
import countryflag

from curl_cffi import requests
from urllib.parse import unquote

# 复用连接
session = requests.Session( impersonate = "chrome" )

# 数据来源
best = session.get("https://bestcf.pages.dev/tiancheng/all.txt",  timeout = 15 )

# 转换数据
if best.status_code == 200:
    # 筛选多余节点
    text = re.sub( r"^.*BestCF.*(?:\r?\n|$)", "", best.text, flags=re.MULTILINE )

    def rule(m):
        tag = m.group(1)
        return m.group(0) + "aaa#" + tag

    # 移除多余字符
    text = re.sub( r"#.*?(HK|SG|JP|TW|KR|US|DE|中国(?:电信|移动|联通|三网)).*$", rule, text, flags=re.MULTILINE )

    print( text )

    # 缓存写入文件
    # with open("country.txt", "w", encoding="utf-8") as f:
    #    f.writelines( text )
