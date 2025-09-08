
import tkinter as tk
from tkinter import ttk
import os
import json

SAVE_FILE_PATH = 'data.json' # กำหนดชื่อไฟล์สำหรับเก็บข้อมูล

def load_stats():
    """
    ฟังก์ชันสำหรับอ่านค่าล่าสุดจากไฟล์ JSON ตอนเปิดโปรแกรม
    """
    try:
        with open(SAVE_FILE_PATH, 'r', encoding='utf-8') as f:
            data = json.load(f)
            current_rank.set(data.get('rank', 'Iron 1'))
            games_played.set(data.get('games_played', 0))
            wins.set(data.get('wins', 0))
            losses.set(data.get('losses', 0))
            draws.set(data.get('draws', 0)) 
            
    except FileNotFoundError:
        print("ไม่พบไฟล์บันทึกข้อมูล")
    except json.JSONDecodeError:
        print("ไฟล์บันทึกข้อมูลเสียหาย")


def save_state_to_json():
    """
    ฟังก์ชันสำหรับบันทึกสถานะปัจจุบันลงในไฟล์ JSON
    """
    data_to_save = {
        'rank': current_rank.get(),
        'games_played': games_played.get(),
        'wins': wins.get(),
        'losses': losses.get(),
        'draws': draws.get() 
    }
    with open(SAVE_FILE_PATH, 'w', encoding='utf-8') as f:
        json.dump(data_to_save, f, ensure_ascii=False, indent=4)


# --- ฟังก์ชันหลักสำหรับบันทึกข้อมูลลงไฟล์ (ปรับปรุง) ---
def save_stats_to_files(*args):
    """
    ฟังก์ชันนี้จะถูกเรียกทุกครั้งที่ค่ามีการเปลี่ยนแปลง
    เพื่อบันทึกไฟล์ .txt สำหรับ OBS และบันทึกสถานะลง JSON
    """
    try:
        if not os.path.exists('stream_files'):
            os.makedirs('stream_files')
        # ... (ไฟล์ rank, score, wins, losses เหมือนเดิม) ...
        with open('stream_files/rank.txt', 'w', encoding='utf-8') as f:
            f.write(current_rank.get())
        with open('stream_files/score.txt', 'w', encoding='utf-8') as f:
            f.write(f"{games_played.get()}/{total_games.get()}")
        with open('stream_files/wins.txt', 'w', encoding='utf-8') as f:
            f.write(f"ชนะ {wins.get()}")
        with open('stream_files/losses.txt', 'w', encoding='utf-8') as f:
            f.write(f"แพ้ {losses.get()}")
        # เพิ่มไฟล์สำหรับ 'เสมอ'
        with open('stream_files/draws.txt', 'w', encoding='utf-8') as f:
            f.write(f"เสมอ {draws.get()}")
            
    except Exception as e:
        print(f"เกิดข้อผิดพลาดในการบันทึกไฟล์ OBS: {e}")
    
    save_state_to_json()

# --- ฟังก์ชันการทำงานของปุ่ม ---
def update_value(variable, amount):
    if (variable.get() + amount) >= 0:
        variable.set(variable.get() + amount)

def add_win():
    update_value(games_played, 1)
    update_value(wins, 1)

def add_loss():
    update_value(games_played, 1)
    update_value(losses, 1)

# เพิ่มฟังก์ชันสำหรับ 'เสมอ'
def add_draw():
    update_value(games_played, 1)
    update_value(draws, 1)

def remove_win():
    if wins.get() > 0 and games_played.get() > 0:
        update_value(games_played, -1)
        update_value(wins, -1)

def remove_loss():
    if losses.get() > 0 and games_played.get() > 0:
        update_value(games_played, -1)
        update_value(losses, -1)

# เพิ่มฟังก์ชันสำหรับ 'เสมอ'
def remove_draw():
    if draws.get() > 0 and games_played.get() > 0:
        update_value(games_played, -1)
        update_value(draws, -1)

def reset_all():
    current_rank.set("Iron 1")
    games_played.set(0)
    wins.set(0)
    losses.set(0)
    draws.set(0) # เพิ่มการรีเซ็ตค่า 'เสมอ'


# --- สร้างหน้าต่างหลักของโปรแกรม ---
root = tk.Tk()
root.title("โปรแกรมควบคุมสถิติ")
root.geometry("400x300") # เพิ่มความสูงเล็กน้อย
root.resizable(False, False)

# --- ตัวแปรสำหรับเก็บค่า ---
games_played = tk.IntVar(value=0)
total_games = tk.IntVar(value=100)
wins = tk.IntVar(value=0)
losses = tk.IntVar(value=0)
draws = tk.IntVar(value=0) # เพิ่มตัวแปรสำหรับ 'เสมอ'
current_rank = tk.StringVar(value="Iron 1")

# --- สร้างและจัดวาง Widget ---
main_frame = ttk.Frame(root, padding="20")
main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

# ... (ส่วน Rank เหมือนเดิม) ...
ttk.Label(main_frame, text="Rank ปัจจุบัน:").grid(row=0, column=0, sticky=tk.W, pady=5)
ranks = ["Iron", "Bronze", "Silver", "Gold", "Platinum", "Diamond", "Ascendant", "Immortal"]
rank_levels = [f"{rank} {level}" for rank in ranks for level in [1, 2, 3]]
rank_dropdown = ttk.OptionMenu(main_frame, current_rank, current_rank.get(), *rank_levels)
rank_dropdown.grid(row=0, column=1, columnspan=3, sticky=(tk.W, tk.E))

# --- ส่วนของ ชนะ ---
ttk.Label(main_frame, text="ชนะ (Win):").grid(row=1, column=0, sticky=tk.W, pady=5)
ttk.Label(main_frame, textvariable=wins, font=("Helvetica", 12, "bold")).grid(row=1, column=1)
ttk.Button(main_frame, text="เพิ่ม +", command=add_win).grid(row=1, column=2, padx=5)
ttk.Button(main_frame, text="ลด -", command=remove_win).grid(row=1, column=3, padx=5)

# --- ส่วนของ แพ้ ---
ttk.Label(main_frame, text="แพ้ (Loss):").grid(row=2, column=0, sticky=tk.W, pady=5)
ttk.Label(main_frame, textvariable=losses, font=("Helvetica", 12, "bold")).grid(row=2, column=1)
ttk.Button(main_frame, text="เพิ่ม +", command=add_loss).grid(row=2, column=2, padx=5)
ttk.Button(main_frame, text="ลด -", command=remove_loss).grid(row=2, column=3, padx=5)

# --- ส่วนของ เสมอ (เพิ่มใหม่) ---
ttk.Label(main_frame, text="เสมอ (Draw):").grid(row=3, column=0, sticky=tk.W, pady=5)
ttk.Label(main_frame, textvariable=draws, font=("Helvetica", 12, "bold")).grid(row=3, column=1)
ttk.Button(main_frame, text="เพิ่ม +", command=add_draw).grid(row=3, column=2, padx=5)
ttk.Button(main_frame, text="ลด -", command=remove_draw).grid(row=3, column=3, padx=5)

# --- ปุ่ม Reset ---
ttk.Button(main_frame, text="รีเซ็ตค่าทั้งหมด", command=reset_all).grid(row=4, column=0, columnspan=4, pady=20)


# --- เชื่อมการเปลี่ยนแปลงค่าทั้งหมดกับการบันทึกไฟล์ ---
current_rank.trace_add("write", save_stats_to_files)
wins.trace_add("write", save_stats_to_files)
losses.trace_add("write", save_stats_to_files)
draws.trace_add("write", save_stats_to_files) # เพิ่มการ trace ค่า 'เสมอ'
games_played.trace_add("write", save_stats_to_files)

# --- ส่วนที่สำคัญที่สุด ---
load_stats()
save_stats_to_files()

# --- ทำให้โปรแกรมทำงาน ---
root.mainloop()