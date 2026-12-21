import tkinter as tk
from tkinter import messagebox

def main():
    root = tk.Tk()
    root.withdraw()  # 隱藏主視窗，只留對話框
    messagebox.showinfo("成功！", "哈囉！這是在 GitHub Actions 雲端打包出來的 .exe 執行檔！\n你的電腦完全不需要安裝 Python！")

if __name__ == "__main__":
    main()
