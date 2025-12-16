import os
import time
import urllib.request
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from tqdm import tqdm

SAVE_DIR = "dataset"
KEYWORDS = [
    "Clownfish",
    "Blue Tang",
    "Seahorse",
    "Lionfish",
    "Moorish Idol",
    "Mandarinfish",
    "Royal Gramma"
]
MAX_IMAGES_PER_KEYWORD = 150

options = Options()
options.add_argument('--disable-gpu')
options.add_argument('--no-sandbox')
options.add_argument("user-agent=Mozilla/5.0 (Windows NT 10.0; Win64; x64)")

driver = webdriver.Chrome(options=options)

for keyword in KEYWORDS:
    print(f"\n--- {keyword} 이미지 검색 중... ---")

    save_path = os.path.join(SAVE_DIR, keyword)
    os.makedirs(save_path, exist_ok=True)

    image_count = 0
    for start in range(0, 200, 20):  # 페이지별로 반복 요청
        if image_count >= MAX_IMAGES_PER_KEYWORD:
            break

        url = f"https://www.google.com/search?q={keyword}+fish&tbm=isch&start={start}&sa=N"
        driver.get(url)
        time.sleep(2)

        thumbnails = driver.find_elements(By.CSS_SELECTOR, "img.DS1iW")
        print(f"--- [{start}] 썸네일 수: {len(thumbnails)} ---")

        for img in tqdm(thumbnails):
            src = img.get_attribute("src")
            if src and src.startswith("http"):
                try:
                    filename = os.path.join(save_path, f"{keyword}_{image_count}.jpg")
                    urllib.request.urlretrieve(src, filename)
                    image_count += 1
                except:
                    continue

            if image_count >= MAX_IMAGES_PER_KEYWORD:
                break

    print(f"--- {keyword} 저장 완료: {image_count}장 ---")

driver.quit()
print("\n--- 전체 크롤링 완료! ---")
