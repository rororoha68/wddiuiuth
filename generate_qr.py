"""굿즈용 QR 생성기.  사용법:  pip install segno  →  python generate_qr.py
- BASE_URL 을 실제 배포 주소로 바꾸세요 (인쇄 후엔 바꿀 수 없으니 본인 도메인 권장)
- GOODS 의 번호는 index.html 의 CONFIG.goods 키와 맞춰주세요
- SVG(인쇄용, 벡터)와 PNG(미리보기)를 qr/ 폴더에 만듭니다
"""
import os, segno

BASE_URL = "https://example.com/"      # ← 실제 주소로 교체 (끝에 / 포함)
GOODS = ["1"]                          # 예: ["1","2","3"]  → ?k=1, ?k=2 ...

os.makedirs("qr", exist_ok=True)
for k in GOODS:
    url = f"{BASE_URL}?k={k}"
    # error='h': 최대 오류정정(약 30%) → 키링이 긁히거나 작게 인쇄돼도 인식률 높음
    qr = segno.make(url, error="h", micro=False)
    qr.save(f"qr/dudu_{k}.svg", scale=10, border=4, dark="#000000", light="#ffffff")
    qr.save(f"qr/dudu_{k}.png", scale=20, border=4, dark="#000000", light="#ffffff")
    print("생성:", url)
