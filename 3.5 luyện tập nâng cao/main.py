import os
import re
import requests
from datetime import datetime
import time

# =========================
# 🔑 API KEY DEEPSEEK
# =========================
API_KEY = "sk-83b652aa49744adcbbd313a592a7e824"

# =========================
# 1. TÁCH BÀI
# =========================
def parse_exercises(text):
    pattern = r"Bài\s*(\d+):(.+?)(?=Bài\s*\d+:|$)"
    matches = re.findall(pattern, text, re.S)

    return [{"id": num, "content": content.strip()} for num, content in matches]


# =========================
# 2. GỌI API DEEPSEEK (FIX LỖI)
# =========================
def generate_code_with_ai(ex):
    prompt = f"""
    Viết chương trình Python cho bài sau:

    {ex['content']}

    Yêu cầu:
    - Có input()
    - In kết quả rõ ràng
    - Code chạy được ngay
    - Không giải thích
    """

    url = "https://api.deepseek.com/v1/chat/completions"

    headers = {
        "Authorization": f"Bearer {API_KEY}",
        "Content-Type": "application/json"
    }

    data = {
        "model": "deepseek-chat",  # ✅ model ổn định
        "messages": [
            {"role": "user", "content": prompt}
        ],
        "temperature": 0.2
    }

    # 🔥 retry 3 lần
    for i in range(3):
        try:
            response = requests.post(url, headers=headers, json=data)
            result = response.json()

            # DEBUG nếu lỗi
            if "choices" not in result:
                print("❌ API ERROR:", result)
                time.sleep(3)
                continue

            return result["choices"][0]["message"]["content"]

        except Exception as e:
            print("❌ Exception:", e)
            time.sleep(3)

    return "# Loi API (het quota hoac key sai)"


# =========================
# 3. TẠO FILE
# =========================
def create_files(exercises):
    if not os.path.exists("output"):
        os.makedirs("output")

    files = []

    for ex in exercises:
        filename = f"output/Bai{ex['id']}.py"

        print(f"⏳ Đang tạo {filename} ...")

        code = generate_code_with_ai(ex)

        with open(filename, "w", encoding="utf-8") as f:
            f.write(code)

        files.append(filename)

        time.sleep(2)  # tránh rate limit

    return files


# =========================
# 4. PUSH GITHUB
# =========================
def git_push():
    os.system("git add .")
    os.system(f'git commit -m "auto generate {datetime.now()}"')
    os.system("git push")


# =========================
# MAIN
# =========================
if __name__ == "__main__":

    text = """
    Bài 4: Viết chương trình nhập một số nguyên dương và kiểm tra xem số đó có chia hết cho 2 hoặc cho 3 hoặc cả hai hay không?
    Bài 5: Viết chương trình giải phương trình bậc 2: a*x*x + b*x + c = 0.
    """

    exercises = parse_exercises(text)

    files = create_files(exercises)

    print("✅ Đã tạo file:", files)

    git_push()