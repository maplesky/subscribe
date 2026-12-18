# 依赖库
import re
import base64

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
	    list.append(f"{ip}#{remark}")

	print( list )
