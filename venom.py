import os
import requests

def get_free_proxies_vn():
    proxies = []
    try:
        # Lấy proxy HTTP, timeout 2000ms, chỉ Việt Nam (VN)
        url = "https://api.proxyscrape.com/v2/?request=getproxies&protocol=http&timeout=2000&country=VN"
        r = requests.get(url, timeout=10)
        new_proxies = r.text.strip().split("\n")
        proxies.extend(new_proxies)
    except Exception as e:
        print(f"Lỗi lấy proxy từ proxyscrape.com: {e}")
    return [p.strip() for p in proxies if p.strip()]

def update_proxy_file(filename="proxy.txt"):
    # Tạo file nếu chưa tồn tại
    if not os.path.exists(filename):
        open(filename, "w").close()
        print(f"Đã tạo file {filename}")

    # Đọc proxy cũ
    with open(filename, "r", encoding="utf-8") as f:
        old_proxies = [line.strip() for line in f if line.strip()]

    # Lấy proxy mới từ VN
    print("Đang lấy danh sách proxy VN...")
    new_proxies = get_free_proxies_vn()

    # Gộp và lọc trùng
    all_proxies = list(set(old_proxies + new_proxies))

    # Ghi lại file
    with open(filename, "w", encoding="utf-8") as f:
        f.write("\n".join(all_proxies))

    print(f"Đã gộp và lưu {len(all_proxies)} proxy vào {filename}")
    print(f"Trong đó có {len(new_proxies)} proxy mới từ VN.")

if __name__ == "__main__":
    update_proxy_file()
