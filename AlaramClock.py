import tkinter as tk
from tkinter import messagebox, filedialog
import datetime
import time
import threading
import pyttsx3
import pygame
import random
import os
from PIL import Image, ImageTk

# Initialize TTS and Sound
tts = pyttsx3.init()
pygame.mixer.init()

default_sound = "alarm.mp3"
alarm_log_file = "alarm_log.txt"
motivational_quotes = [
    "Start your day with purpose!",
    "You are capable of amazing things!",
    "Believe you can and you're halfway there.",
    "Make today count!",
    "Great things never come from comfort zones."
]

alarms = []

# Play sound
def play_sound(file):
    try:
        pygame.mixer.music.load(file)
        pygame.mixer.music.play()
    except:
        messagebox.showerror("Sound Error", "Couldn't play alarm sound!")

# Speak greeting
def speak(text):
    tts.say(text)
    tts.runAndWait()

# Show quote
def show_quote():
    quote = random.choice(motivational_quotes)
    messagebox.showinfo("🌟 Motivation", quote)

# Log alarm
def log_alarm(alarm_time):
    with open(alarm_log_file, "a") as f:
        f.write(f"Alarm Triggered: {alarm_time} | {datetime.datetime.now()}\n")

# Alarm logic
def alarm_loop(alarm_time, sound_file):
    while True:
        if datetime.datetime.now() >= alarm_time:
            play_sound(sound_file)
            speak("Good Morning! Time to wake up!")
            show_quote()
            log_alarm(alarm_time.strftime("%Y-%m-%d %H:%M:%S"))

            if messagebox.askyesno("Snooze?", "Snooze for 5 minutes?"):
                alarm_time += datetime.timedelta(minutes=5)
                continue
            break
        time.sleep(1)

def start_alarm_thread(alarm_time, sound_file):
    threading.Thread(target=alarm_loop, args=(alarm_time, sound_file), daemon=True).start()

# GUI Actions
def set_alarm():
    try:
        hour = int(hour_entry.get())
        minute = int(minute_entry.get())
        second = int(second_entry.get())
        am_pm = ampm_var.get()

        if am_pm == "PM" and hour != 12:
            hour += 12
        if am_pm == "AM" and hour == 12:
            hour = 0

        now = datetime.datetime.now()
        alarm_time = now.replace(hour=hour, minute=minute, second=second, microsecond=0)
        if alarm_time < now:
            alarm_time += datetime.timedelta(days=1)

        sound_file = sound_path.get() if sound_path.get() else default_sound
        alarms.append((alarm_time, sound_file))
        alarm_listbox.insert(tk.END, f"⏰ {alarm_time.strftime('%I:%M:%S %p')}")
        start_alarm_thread(alarm_time, sound_file)
        messagebox.showinfo("Alarm Set", f"Alarm is set for {alarm_time.strftime('%I:%M:%S %p')}")
    except Exception as e:
        messagebox.showerror("Invalid Input", str(e))

def choose_sound():
    file = filedialog.askopenfilename(filetypes=[("Audio Files", "*.mp3 *.wav")])
    if file:
        sound_path.set(file)

# ---------------- UI SETUP ------------------
root = tk.Tk()
root.title("Ultimate Alarm Clock ⏰")
root.geometry("700x600")
bg_image = Image.open("flower.jpg")
bg_image = bg_image.resize((700, 600))  # Resize to fit the window
bg_photo = ImageTk.PhotoImage(bg_image)

# Set image as background label
background_label = tk.Label(root, image=bg_photo)
background_label.place(x=0, y=0, relwidth=1, relheight=1)
background_label.lower()

# Fonts
title_font = ("Cooper Black", 18, "bold")
label_font = ("Cooper Black", 12)
button_font = ("Coopr Black", 11, "bold")

# Header
header = tk.Label(root, text="Ultimate Alarm Clock", font=title_font, bg="#F5FFFA", fg="#000000", pady=10)
header.pack(fill=tk.X)

# Time input
tk.Label(root, text="Set Alarm Time (HH MM SS)", font=label_font, bg="#f5f5fa").pack(pady=(20, 5))

time_frame = tk.Frame(root, bg="#d6f5ff")
time_frame.pack()

hour_entry = tk.Entry(time_frame, width=4, font=label_font, justify='center')
hour_entry.insert(0, "07")
hour_entry.pack(side=tk.LEFT, padx=5)

minute_entry = tk.Entry(time_frame, width=4, font=label_font, justify='center')
minute_entry.insert(0, "00")
minute_entry.pack(side=tk.LEFT, padx=5)

second_entry = tk.Entry(time_frame, width=4, font=label_font, justify='center')
second_entry.insert(0, "00")
second_entry.pack(side=tk.LEFT, padx=5)

ampm_var = tk.StringVar(value="AM")
tk.OptionMenu(time_frame, ampm_var, "AM", "PM").pack(side=tk.LEFT, padx=5)

# Sound selection
sound_path = tk.StringVar()
tk.Button(root, text="🎵 Choose Alarm Sound", command=choose_sound, font=button_font, bg="#74b9ff", fg="white", padx=10).pack(pady=10)

# Set Alarm Button
tk.Button(root, text="⏰ Set Alarm", command=set_alarm, font=button_font, bg="#E6E6FA", fg="black", padx=15).pack(pady=15)

# Alarm List
tk.Label(root, text="🗓️ Scheduled Alarms", font=label_font, bg="#f5f5fa").pack(pady=5)
alarm_listbox = tk.Listbox(root, width=35, font=("Courier", 10), fg="#2d3436")
alarm_listbox.pack(pady=5)

# Footer
tk.Label(root, text="Built with ❤️ by Anvesha", font=("Times New Roman", 10), bg="#daf5dc", fg="#636e72").pack(side=tk.BOTTOM, pady=15)

root.mainloop()
