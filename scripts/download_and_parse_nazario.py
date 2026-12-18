import os
import requests

base_url = "https://monkey.org/~jose/phishing/"
files_to_download = [
    "20051114.mbox",
    "phishing0.mbox", "phishing1.mbox", "phishing2.mbox", "phishing3.mbox",
    "phishing-2015", "phishing-2016", "phishing-2017", "phishing-2018",
    "phishing-2019", "phishing-2020", "phishing-2021", "phishing-2022",
    "phishing-2023", "phishing-2024", "phishing-2025"
]

save_dir = "data/raw/nazario_mbox"
os.makedirs(save_dir, exist_ok=True)

for filename in files_to_download:
    url = base_url + filename
    save_path = os.path.join(save_dir, filename)
    print(f"Đang tải {filename}...")

    resp = requests.get(url, stream=True)
    if resp.status_code == 200:
        with open(save_path, "wb") as f:
            for chunk in resp.iter_content(chunk_size=8192):
                f.write(chunk)
        print(f"-> Xong: {filename}")
    else:
        print(f"-> Lỗi ({resp.status_code}): {filename}")

import os
import re
import mailbox
import pandas as pd
from email.header import decode_header
from bs4 import BeautifulSoup


# Hàm giải mã an toàn, tự động sửa lỗi cú pháp charset trong email rác
def safe_decode(payload, charset):
    if not payload:
        return ""
    if not charset:
        charset = 'utf-8'
    else:
        # Xóa chữ 'charset=', dấu ngoặc kép và khoảng trắng dư thừa
        charset = charset.lower().replace('charset=', '').strip(' "\';')

    try:
        return payload.decode(charset, errors='ignore')
    except LookupError:
        # Nếu bảng mã bị sai hoàn toàn (VD: 'unknown-8bit', 'x-user-defined'), dùng latin-1 dự phòng
        return payload.decode('latin-1', errors='ignore')


# 1. Hàm giải mã tiêu đề / địa chỉ email bị mã hóa Base64 hoặc Quoted-Printable
def decode_mime_header(header_val):
    if not header_val:
        return ""
    try:
        decoded_parts = decode_header(str(header_val))
        result = []
        for part, encoding in decoded_parts:
            if isinstance(part, bytes):
                result.append(part.decode(encoding or 'utf-8', errors='ignore'))
            else:
                result.append(str(part))
        return "".join(result).strip()
    except Exception:
        return str(header_val).strip()


# 2. Hàm trích xuất địa chỉ email thuần từ chuỗi (VD: "Support <info@abc.com>" -> "info@abc.com")
def extract_email_address(text):
    if not text:
        return ""
    match = re.search(r'[\w\.-]+@[\w\.-]+\.\w+', text)
    return match.group(0).lower() if match else text.lower().strip()


# 3. Hàm bóc tách nội dung văn bản sạch, danh sách URL và kiểm tra giả mạo link (Href Mismatch)
def extract_body_and_urls(msg):
    plain_text = ""
    html_text = ""

    if msg.is_multipart():
        for part in msg.walk():
            content_type = part.get_content_type()
            content_disp = str(part.get("Content-Disposition", ""))

            # Bỏ qua file đính kèm và hình ảnh mã hóa Base64
            if "attachment" in content_disp or content_type.startswith("image/"):
                continue

            payload = part.get_payload(decode=True)
            if not payload:
                continue
            charset = part.get_content_charset() or 'utf-8'
            text = safe_decode(payload, part.get_content_charset())

            if content_type == "text/plain":
                plain_text += text + " "
            elif content_type == "text/html":
                html_text += text + " "
    else:
        payload = msg.get_payload(decode=True)
        if payload:
            charset = msg.get_content_charset() or 'utf-8'
            text = safe_decode(payload, msg.get_content_charset())
            if msg.get_content_type() == "text/html":
                html_text = text
            else:
                plain_text = text

    urls = []
    href_mismatch_count = 0
    clean_body = plain_text.strip()

    if html_text:
        soup = BeautifulSoup(html_text, "html.parser")
        for a in soup.find_all('a', href=True):
            href = a['href'].strip()
            urls.append(href)
            # Kiểm tra nếu chữ hiển thị là một URL nhưng lại trỏ về tên miền khác (kỹ thuật lừa đảo phổ biến)
            link_text = a.get_text(strip=True)
            if link_text.startswith("http") and href.startswith("http"):
                try:
                    if link_text.split('/')[2].lower() != href.split('/')[2].lower():
                        href_mismatch_count += 1
                except IndexError:
                    # Bắt luôn trường hợp hacker cố tình viết sai cú pháp như 'https:/fedex.com'
                    href_mismatch_count += 1

        # Nếu plain_text quá ngắn hoặc rỗng, lấy nội dung chữ từ HTML
        if len(clean_body) < 50:
            clean_body = soup.get_text(separator=" ", strip=True)

    # Quét thêm các URL dạng text thuần
    urls.extend(re.findall(r'https?://[^\s<>"]+', plain_text))
    unique_urls = list(set(urls))

    return clean_body, unique_urls, href_mismatch_count, int(bool(html_text))


# 4. Duyệt qua toàn bộ thư mục nazario_raw và đọc từng file mbox
raw_dir = "data/raw/nazario_mbox"
all_records = []

for filename in sorted(os.listdir(raw_dir)):
    file_path = os.path.join(raw_dir, filename)
    if not os.path.isfile(file_path):
        continue

    print(f"Đang xử lý file: {filename}...")
    mbox = mailbox.mbox(file_path)
    file_count = 0

    for msg in mbox:
        subject = decode_mime_header(msg['subject'])
        # Bỏ qua email hệ thống nội bộ nằm đầu file mbox
        if "FOLDER INTERNAL DATA" in subject:
            continue

        sender_raw = decode_mime_header(msg['from'])
        receiver_raw = decode_mime_header(msg['to'])
        return_path_raw = decode_mime_header(msg['return-path'])

        sender_email = extract_email_address(sender_raw)
        receiver_email = extract_email_address(receiver_raw)
        return_path_email = extract_email_address(return_path_raw)

        # Đặc trưng pháp y Header
        sender_domain = sender_email.split('@')[-1] if '@' in sender_email else ""
        return_domain = (
            return_path_email.split('@')[-1] if '@' in return_path_email else ""
        )
        is_sender_mismatch = int(
            bool(sender_domain and return_domain and sender_domain != return_domain)
        )
        has_dkim = int(msg['DKIM-Signature'] is not None)
        received_hops = len(msg.get_all('Received') or [])

        body, urls, href_mismatch, has_html = extract_body_and_urls(msg)

        all_records.append({
            'source_file': filename,
            'sender': sender_email,
            'sender_domain': sender_domain,
            'return_path': return_path_email,
            'is_sender_mismatch': is_sender_mismatch,
            'receiver': receiver_email,
            'date': msg['date'] or "",
            'subject': subject,
            'body': body,
            'urls': " ; ".join(urls),
            'url_count': len(urls),
            'href_mismatch_count': href_mismatch,
            'has_html': has_html,
            'has_dkim': has_dkim,
            'received_hops': received_hops,
            'label': 1  # Toàn bộ kho Nazario đều là Phishing/Spam
        })
        file_count += 1

    print(f" -> Đọc được {file_count} email từ {filename}")

# 5. Gộp thành DataFrame và lưu ra file CSV/Parquet
nazario_df = pd.DataFrame(all_records)
print("\n==========================================")
print("Tổng số email trích xuất được:", nazario_df.shape)
print("Các cột dữ liệu:", nazario_df.columns.tolist())

# Lưu ra file để sử dụng cho các bước sau
os.makedirs("data/processed", exist_ok=True)
nazario_df.to_csv("data/processed/nazario_parsed_full.csv", index=False)
print("Đã lưu thành công ra file: nazario_parsed_full.csv")
