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
		# 移除字符
		remark = remark.replace("%EF%BF%BD%EF%BF%BD%E2%84%A2%EF%B8%8F%E3%80%90%E5%85%8D%E8%B4%B9%E5%85%B1%E4%BA%AB%E3%80%91", "")
	    list.append(f"{ip}#{remark}")

	print( list )
