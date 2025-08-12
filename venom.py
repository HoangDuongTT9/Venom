import os
import requests
from bs4 import BeautifulSoup

def get_free_proxies():
    proxies = []
    try:
        url = "https://api.proxyscrape.com/v2/?request=getproxies&protocol=http&timeout=2000&country=all"
        r = requests.get(url, timeout=10)
        new_proxies = r.text.strip().split("\n")
        proxies.extend(new_proxies)
    except Exception as e:
        print(f"Lỗi lấy proxy từ proxyscrape.com: {e}")

    proxies = list(set([p.strip() for p in proxies if p.strip()]))
    return proxies

def update_proxy_file(filename="proxy.txt"):
    if not os.path.exists(filename):
        open(filename, "w").close()
        print(f"Đã tạo file {filename}")

    print("Đang lấy danh sách proxy...")
    proxies = get_free_proxies()

    if proxies:
        with open(filename, "w", encoding="utf-8") as f:
            f.write("\n".join(proxies))
        print(f"Đã lưu {len(proxies)} proxy vào {filename}")
    else:
        print("Không lấy được proxy nào.")

if __name__ == "__main__":
    update_proxy_file()
