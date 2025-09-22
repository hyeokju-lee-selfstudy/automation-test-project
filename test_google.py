from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# 1) 크롬 드라이버 실행 (PATH에 이미 등록했으므로 그냥 Chrome() 호출 가능)
driver = webdriver.Chrome()

# 2) 구글 열기
driver.get("https://www.google.com")

# 3) 검색창 찾기 + 검색어 입력
search_box = driver.find_element(By.NAME, "q")
search_box.send_keys("QA Automation 시작하기")
search_box.submit()

# 4) 결과 확인 잠깐 대기
time.sleep(3)

# 5) 브라우저 닫기
driver.quit()