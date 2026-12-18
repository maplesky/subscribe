# 依赖库
from curl_cffi import requests

# 复用连接
session = requests.Session(
	retry = 3,
	timeout = 15,
	impersonate = "chrome"
	
)

# 数据来源
basic = session.get("https://google.sosorg.nyc.mn/sub?uuid=00000000-0000-4000-8000-000000000000&host=example.com")

# 转换数据
if basic.status_code == 200 and "<pre" in basic.text:
    m = re.search(r"<pre[^>]*>(.*?)</pre>", basic.text, re.S | re.I)
    if m:
        data = m.group(1)
        print( data )
