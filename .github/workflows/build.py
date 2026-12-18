# 依赖库
import json
import time
from curl_cffi import requests
from urllib.parse import urlparse, parse_qsl
from concurrent.futures import ThreadPoolExecutor, as_completed

# 临时缓存
cache = []

# 复用连接
session = requests.Session(
	retry = 3,
	timeout = 15,
	impersonate = "chrome"
	
)

              headers = {
                  'User-Agent': 'clash',
                  'Accept': '*/*'
              }


# 转换数据
basic = session.get("https://sub.mia.xx.kg/sub?uuid=00000000-0000-4000-8000-000000000000&host=example.com")


print( basic )
