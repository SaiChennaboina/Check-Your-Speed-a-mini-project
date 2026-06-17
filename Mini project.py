from tkinter import *

root = Tk()
root.title("Check Your Speed")
root.geometry("900x700")
root.configure(bg="black")
sample = '''VVIT University is recognized as a premier institution in Andhra Pradesh. Spanning a 50-acre campus,
including a Google Code Lab and a Siemens Centre of Excellence. Known for its rigorous academic standards and structured environment,
VVIT achieves a placement rate of over 75%, attracting prominent multinational companies.'''
Time = 60
started = False

def start(event):
    global started
    if not started:
        started = True
        countdown()

def countdown():
    global Time
    timer_label.config(text=f"Time Left: {Time} seconds")
    if Time == 0:
        finish_test()
    else:
        Time -= 1
        root.after(1000, countdown)

def check_speed(event=None):
    typed_text = text_entry.get("1.0", END).strip()
    text_entry.tag_add("correct", "1.0", END)
    text_entry.tag_remove("incorrect", "1.0", END)

    correct_chars=0
    for i in range(len(typed_text)):
        if i < len(sample) and typed_text[i] == sample[i]:
            text_entry.tag_add("correct", f"1.{i}", f"1.{i+1}")
            correct_chars += 1
        else:
            text_entry.tag_add("incorrect", f"1.0+{i}c", f"1.0+{i+1}c")
    accuracy = (correct_chars / len(sample)) * 100 if sample else 0
    accuracy_label.config(text=f"Accuracy: {accuracy:.2f}%")

def finish_test():
    typed_text = text_entry.get("1.0", END).strip()
    characters = len(typed_text)
    wpm = (characters / 5) * (60 / 60)  # Words per minute
    result_label.config(text=f"You typed {wpm:.2f} words per minute.")
    text_entry.config(state=DISABLED)

def reset():
    global Time, started

    Time = 60
    started = False
    timer_label.config(text = "60s")
    accuracy_label.config(text="Accuracy: 0%")
    result_label.config(text="")

    text_entry.config(state=NORMAL)
    text_entry.delete("1.0", END)  

    text_entry.tag_remove("correct", "1.0", END)
    text_entry.tag_remove("incorrect", "1.0", END)

title = Label(root, text="Check Your Speed!!", font=("Segoe UI", 24,"bold"), fg="Yellow", bg="#1e1e1e") 
title.pack(pady=20)

info_frame = Frame(root, bg="#1e1e1e")
info_frame.pack()

timer_label = Label(info_frame, text=f"Time Left: {Time} seconds", font=("Segoe UI", 14), fg="Red", bg="#1e1e1e")
timer_label.pack(side=LEFT, padx=10)

result_label = Label(info_frame, text="", font=("Segoe UI", 14), fg="white", bg="black")
result_label.pack(side=LEFT, padx=10)

accuracy_label = Label(info_frame, text="", font=("Segoe UI", 14), fg="white", bg="black")
accuracy_label.pack(side=LEFT, padx=10)

paragraph_box = Text(root, wrap=WORD, font=("Segoe UI", 14), fg="Green", bg="#2d2d2d", height=5, width=100)
paragraph_box.insert(END, sample)
paragraph_box.config(state=DISABLED)
paragraph_box.pack(pady=20)

text_entry = Text(root, wrap=WORD, font=("Segoe UI", 14), fg="white", bg="#2d2d2d", height=5, width=100)
text_entry.pack(pady=20)
text_entry.bind("<KeyPress>", start)
text_entry.bind("<KeyRelease>", check_speed)

text_entry.tag_configure("correct", foreground="green")
text_entry.tag_configure("incorrect", foreground="red")

reset_button = Button(root, text="Reset", font=("Segoe UI", 14), fg="white", bg="#2d2d2d", command=reset)
reset_button.pack(pady=10)
root.mainloop()