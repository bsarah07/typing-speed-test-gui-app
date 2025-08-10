
import cohere
import tkinter as tk
from tkinter import messagebox
COHERE_API_KEY = "" #get your own
example_paragraph = "Life is a constant journey of growth, shaped by the choices we make and the lessons we learn along the way. Every challenge we face, no matter how small, builds resilience and helps us understand our own strength. Success is rarely the result of luck alone; it comes from consistent effort, patience, and the courage to step outside our comfort zone. We often find ourselves waiting for the “perfect moment” to start, but the truth is that progress begins when we take action, even if the conditions aren’t ideal. Relationships, passions, and personal goals all thrive when nurtured with genuine attention and dedication. The path forward may not always be clear, but each step we take brings us closer to the life we envision. In the end, it’s not just about reaching the destination—it’s about embracing the journey and the person we become along the way."
one_minute = 60
paragraph = ""

# Generates paragraph to type
def generate_paragraph():
    global paragraph
    # Commented out in order not to waste API tokens
    co = cohere.Client(COHERE_API_KEY)
    response = co.generate(
        prompt="Write one single random, interesting paragraph of exactly 110 words long.",
        max_tokens=180
    )
    paragraph = response.generations[0].text.strip()
    return paragraph

# result calculation Mechanism
def process_result():
    text_entry_data = text_entry.get("1.0", tk.END).strip()
    user_words = text_entry_data.split()
    mistakes = 0
    paragraph_split = paragraph.split()
    for _ in range(0,len(user_words)):
        if paragraph_split[_] != user_words[_]:
            mistakes += 1
    score = len(user_words) - mistakes
    messagebox.showinfo(title="Results",
                        message=f"You typed {len(user_words)} WPM\nBut {mistakes} of them were mistakes\nYour score is : {score} WPM")



# Timer Mechanism
def count_down(count=one_minute):
    if count == 60:
        text_entry.delete("1.0", tk.END)
    canvas.itemconfig(timer_text, text=f"Time left: {count}s")
    if count > 0:
        window.after(1000, count_down, count - 1)
    elif count == 0:
        process_result()




if __name__ == "__main__":
    # Window setup
    window = tk.Tk()
    window.title("Typing speed test")
    window.geometry("1000x700")

    # Start Timer Button setup
    start_button = tk.Button(
        window,
        text="Start Timer",
        font=("Arial", 16, "bold"),
        bg="#ff85c1",
        fg="white",
        relief="flat",
        bd=0,
        padx=20,
        pady=10,
        cursor="hand2",
        command=count_down
    )
    start_button.place(x=70, y=40)



    #Timer
    canvas = tk.Canvas(width=300,
                       height=100,
                       highlightthickness=0)
    timer_text = canvas.create_text(150, 50, text="Time left: 60s", fill="#7D8D86", font=("Arial", 30, "bold"))
    canvas.place(x=620,y=20)


    # Paragraph Label setup
    paragraph_label = tk.Label(window,
                     padx=25,
                     pady=20,
                     justify= "left",
                     text=generate_paragraph(),
                     font=("Arial", 14, "normal"),
                     wraplength=800,
                     bd=2,
                     relief="solid",
                     fg="black",
                     bg= "#ffe9ec")
    paragraph_label.place(x=70,y=110)

    text_entry = tk.Text(
        window,
        width=73,
        height=7,
        bg="white",
        fg="black",
        font=("Arial", 14),
        relief="flat",
        insertbackground="#b34747",
        padx=20,
        pady = 10
    )
    text_entry.place(x=70,y=410)






    window.mainloop()


