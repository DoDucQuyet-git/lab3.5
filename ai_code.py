import tkinter as tk
from tkinter import scrolledtext

def generate_code():
    prompt = input_box.get("1.0", tk.END).lower()

    code = ""

    if "tổng" in prompt:
        code = '''n = int(input("Nhập n: "))

tong = 0
for i in range(1, n + 1):
    tong += i

print("Tổng là:", tong)'''

    elif "nguyên tố" in prompt:
        code = '''n = int(input("Nhập n: "))

if n < 2:
    print("Không phải số nguyên tố")
else:
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            print("Không phải số nguyên tố")
            break
    else:
        print("Là số nguyên tố")'''

    elif "giai thừa" in prompt:
        code = '''n = int(input("Nhập n: "))

gt = 1
for i in range(1, n + 1):
    gt *= i

print("Giai thừa là:", gt)'''

    elif "fibonacci" in prompt:
        code = '''n = int(input("Nhập số phần tử: "))

a, b = 0, 1
for _ in range(n):
    print(a, end=" ")
    a, b = b, a + b)'''

    elif "max" in prompt or "lớn nhất" in prompt:
        code = '''arr = list(map(int, input("Nhập dãy số: ").split()))
print("Số lớn nhất là:", max(arr))'''

    elif "min" in prompt or "nhỏ nhất" in prompt:
        code = '''arr = list(map(int, input("Nhập dãy số: ").split()))
print("Số nhỏ nhất là:", min(arr))'''

    else:
        code = "Chưa hỗ trợ yêu cầu này 😅"

    output_box.delete("1.0", tk.END)
    output_box.insert(tk.END, code)

# ===== GIAO DIỆN =====
root = tk.Tk()
root.title("Sinh Code Python (Offline)")
root.geometry("650x500")

tk.Label(root, text="Nhập yêu cầu:", font=("Arial", 12)).pack()

input_box = scrolledtext.ScrolledText(root, height=5)
input_box.pack(padx=10, pady=10, fill=tk.BOTH)

tk.Button(root, text="Tạo Code", command=generate_code,
          bg="green", fg="white").pack()

tk.Label(root, text="Kết quả:", font=("Arial", 12)).pack()

output_box = scrolledtext.ScrolledText(root, height=15)
output_box.pack(padx=10, pady=10, fill=tk.BOTH)

root.mainloop()