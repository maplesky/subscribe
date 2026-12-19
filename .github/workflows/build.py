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
    # 筛选多余节点
    text = re.sub( r"^.*BestCF.*(?:\r?\n|$)", "", basic.text, flags=re.MULTILINE )

    # 筛选多余字符
    text = text.replace("天诚优选1 | ", "")
    text = text.replace("🐲™️【免费共享】", "")

    # 移除多余字符
    text = text.replace("%F0%9F%90%B2%E2%84%A2%EF%B8%8F%E3%80%90%E5%85%8D%E8%B4%B9%E5%85%B1%E4%BA%AB%E3%80%91", "")

    # 缓存写入文件
    with open("country.txt", "w", encoding="utf-8") as f:
        f.writelines( text )
