import tkinter as tk
from tkinter import scrolledtext, filedialog, messagebox, ttk
import google.generativeai as ai
import speech_recognition as sr
import threading
import pyttsx3  # Text-to-Speech Library
import os
import random  # For Math Challenge
from PIL import Image
import pytesseract
import fitz  # PyMuPDF for PDF handling


# Initialize Google Generative AI with your API key
API_KEY = 'AIzaSyAT-PnlxsYq4yWtB-_tIXen8eobSA7rEag'  # Replace with your API key
ai.configure(api_key=API_KEY)
model = ai.GenerativeModel("models/gemini-2.5-pro")
chat = model.start_chat()

chat_history = []
attached_file_data = None
dark_mode = True
voice_response_required = False  # Flag to control voice response

# Initialize Text-to-Speech Engine
tts_engine = pyttsx3.init()
tts_engine.setProperty('rate', 150)  # Speed of speech
tts_engine.setProperty('volume', 0.9)  # Volume (0.0 to 1.0)

# Math Challenge Setup
math_questions = []
correct_answers = []
game_over = False


def generate_math_questions():
    global math_questions, correct_answers
    math_questions = []
    correct_answers = []
    for _ in range(10):
        num1, num2 = random.randint(1, 20), random.randint(1, 20)
        if random.choice([True, False]):
            math_questions.append(f"{num1} + {num2}")
            correct_answers.append(num1 + num2)
        else:
            math_questions.append(f"{num1} - {num2}")
            correct_answers.append(num1 - num2)


def start_math_challenge():
    generate_math_questions()
    display_next_question()


def display_next_question():
    global math_questions, correct_answers, game_over
    if math_questions:
        question = math_questions.pop(0)
        answer = correct_answers.pop(0)
        math_window(question, answer)
    else:
        messagebox.showinfo("Congratulations!", "You've completed all the questions!")
        game_over = True


def math_window(question, answer):
    def submit_answer():
        nonlocal question, answer
        user_answer = int(answer_entry.get())
        if user_answer == answer:
            messagebox.showinfo("Correct!", "Well done! Moving to the next question.")
            question_window.destroy()
            display_next_question()
        else:
            messagebox.showinfo("Game Over", "Oops! That was incorrect.")
            question_window.destroy()

    question_window = tk.Toplevel(window)
    question_window.title("Math Challenge")
    question_window.geometry("400x200")
    tk.Label(question_window, text=f"Solve: {question}", font=("Consolas", 16)).pack(pady=20)
    answer_entry = tk.Entry(question_window, font=("Consolas", 14))
    answer_entry.pack(pady=10)
    tk.Button(question_window, text="Submit", command=submit_answer, font=("Consolas", 14)).pack(pady=10)


# Chatbot functions
def get_ai_response(user_input):
    return chat.send_message(user_input).text


def send_message():
    global voice_response_required
    voice_response_required = False  # Reset flag for normal text input
    user_input = search_entry.get()
    if user_input.strip():
        chat_box.config(state=tk.NORMAL)
        chat_box.insert(tk.END, f"\n{' ' * 60}You: {user_input}\n", "user")
        chat_history.append(f"You: {user_input}")
        search_entry.delete(0, tk.END)
        threading.Thread(target=handle_ai_response, args=(user_input,)).start()


def handle_ai_response(user_input):
    global voice_response_required
    try:
        response = get_ai_response(user_input)
        chat_box.insert(tk.END, f"\nTriova: {response}\n", "bot")
        chat_history.append(f"Triova: {response}")
        if voice_response_required:  # Only speak response for voice input
            speak_response(response)
    except Exception as e:
        chat_box.insert(tk.END, f"\nError: {str(e)}\n", "bot")
    chat_box.config(state=tk.DISABLED)


def handle_option_selection(event):
    """
    Handle dropdown menu selections for various options.
    """
    selected_option = options_menu.get()
    if selected_option == "Attach File":
        attach_file()
    elif selected_option == "Switch Theme":
        set_theme()
    elif selected_option == "Math Challenge":
        start_math_challenge()
    elif selected_option == "View History":
        view_history()
    options_menu.set("Options")


# Main application with updated options
def open_chat_window():
    global window, chat_box, search_entry, input_frame, options_menu
    window = tk.Tk()
    window.title("Triova AI")
    window.geometry("900x650")
    window.configure(bg="#6a0dad")

    chat_box = scrolledtext.ScrolledText(window, state=tk.DISABLED, bg="#000000", fg="#ffffff", font=("Consolas", 16))
    chat_box.pack(fill=tk.BOTH, expand=True, padx=10, pady=(10, 5))
    chat_box.tag_configure("user", justify="right", foreground="#34B7F1")
    chat_box.tag_configure("bot", justify="left", foreground="#25D366")

    input_frame = tk.Frame(window, bg="#551a8b")
    input_frame.pack(fill=tk.X, padx=10, pady=(5, 10))

    search_entry = tk.Entry(input_frame, font=("Consolas", 16), bg="#808080", fg="#ffffff")
    search_entry.grid(row=0, column=0, sticky="ew", padx=5, pady=5, ipady=8)

    tk.Button(input_frame, text="Send", width=10, bg="#D4AF37", command=send_message).grid(row=0, column=1, padx=5)
    tk.Button(input_frame, text="Voice Input", width=12, bg="#D4AF37", command=lambda: threading.Thread(target=process_voice_input).start()).grid(row=0, column=2, padx=5)

    options_menu = ttk.Combobox(
        input_frame,
        values=["Options", "View History", "Attach File", "Switch Theme", "Math Challenge"],
        state="readonly",
        width=15,
    )
    options_menu.grid(row=0, column=3, padx=5)
    options_menu.set("Options")
    options_menu.bind("<<ComboboxSelected>>", handle_option_selection)

    input_frame.grid_columnconfigure(0, weight=1)
    window.mainloop()


# Theme Switching
def set_theme():
    global dark_mode
    if dark_mode:
        window.configure(bg="#f0f0f0")
        chat_box.configure(bg="#ffffff", fg="#000000")
        search_entry.configure(bg="#ffffff", fg="#000000")
        input_frame.configure(bg="#d3d3d3")
    else:
        window.configure(bg="#6a0dad")
        chat_box.configure(bg="#000000", fg="#ffffff")
        search_entry.configure(bg="#808080", fg="#ffffff")
        input_frame.configure(bg="#551a8b")
    dark_mode = not dark_mode

# History Viewer
def view_history():
    history_window = tk.Toplevel(window)
    history_window.title("Chat History")
    history_window.geometry("600x400")
    history_window.configure(bg="#6a0dad")

    tk.Label(
        history_window,
        text="Chat History",
        font=("Consolas", 16, "bold"),
        fg="#ffffff",
        bg="#6a0dad",
    ).pack(pady=10)

    history_text = scrolledtext.ScrolledText(
        history_window, state=tk.NORMAL, font=("Consolas", 14), bg="#000000", fg="#ffffff"
    )
    history_text.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)

    if chat_history:
        history_text.insert(tk.END, "\n".join(chat_history))
    else:
        history_text.insert(tk.END, "No chat history available.")
    history_text.config(state=tk.DISABLED)

    tk.Button(
        history_window,
        text="Close",
        command=history_window.destroy,
        font=("Consolas", 12),
        bg="#D4AF37",
    ).pack(pady=10)

# File Attachment
def attach_file():
    global attached_file_data
    try:
        file_path = filedialog.askopenfilename(
            filetypes=[("PDF files", ".pdf"), ("Image files", ".jpg;.jpeg;.png"), ("Text files", "*.txt")]
        )
        if file_path:
            attached_file_data = file_path
            chat_box.config(state=tk.NORMAL)
            chat_box.insert(tk.END, f"\n{' ' * 60}File attached: {os.path.basename(file_path)}\n", "user")
            chat_box.config(state=tk.DISABLED)
        else:
            messagebox.showwarning("No File Selected", "No file was selected. Please choose a file.")
    except Exception as e:
        messagebox.showerror("Error", f"Failed to attach file: {str(e)}")


# Voice Input
def process_voice_input():
    global voice_response_required
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        try:
            chat_box.config(state=tk.NORMAL)
            chat_box.insert(tk.END, "Listening...\n")
            chat_box.config(state=tk.DISABLED)
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)
            voice_input = recognizer.recognize_google(audio)
            search_entry.delete(0, tk.END)
            search_entry.insert(0, voice_input)
            voice_response_required = True  # Enable voice response for this input
            send_message_with_voice(voice_input)
        except (sr.UnknownValueError, sr.RequestError, Exception) as e:
            messagebox.showerror("Error", f"Error: {str(e)}")


def send_message_with_voice(voice_input):
    if voice_input.strip():
        chat_box.config(state=tk.NORMAL)
        chat_box.insert(tk.END, f"\n{' ' * 60}You: {voice_input}\n", "user")
        chat_history.append(f"You: {voice_input}")
        threading.Thread(target=handle_ai_response, args=(voice_input,)).start()


def speak_response(response_text):
    try:
        tts_engine.say(response_text)
        tts_engine.runAndWait()
    except Exception as e:
        messagebox.showerror("Error", f"Failed to read response aloud: {str(e)}")


# Chat Window
def open_chat_window():
    global window, chat_box, search_entry, input_frame, options_menu
    window = tk.Tk()
    window.title("Triova AI")
    window.geometry("900x650")
    window.configure(bg="#6a0dad")

    chat_box = scrolledtext.ScrolledText(window, state=tk.DISABLED, bg="#000000", fg="#ffffff", font=("Consolas", 16))
    chat_box.pack(fill=tk.BOTH, expand=True, padx=10, pady=(10, 5))
    chat_box.tag_configure("user", justify="right", foreground="#34B7F1")
    chat_box.tag_configure("bot", justify="left", foreground="#25D366")

    input_frame = tk.Frame(window, bg="#551a8b")
    input_frame.pack(fill=tk.X, padx=10, pady=(5, 10))

    search_entry = tk.Entry(input_frame, font=("Consolas", 16), bg="#808080", fg="#ffffff")
    search_entry.grid(row=0, column=0, sticky="ew", padx=5, pady=5, ipady=8)

    tk.Button(input_frame, text="Send", width=10, bg="#D4AF37", command=send_message).grid(row=0, column=1, padx=5)
    tk.Button(input_frame, text="Voice Input", width=12, bg="#D4AF37", command=lambda: threading.Thread(target=process_voice_input).start()).grid(row=0, column=2, padx=5)

    options_menu = ttk.Combobox(
        input_frame,
        values=["Options", "View History", "Attach File", "Switch Theme", "Math Challenge"],
        state="readonly",
        width=15,
    )
    options_menu.grid(row=0, column=3, padx=5)
    options_menu.set("Options")
    options_menu.bind("<<ComboboxSelected>>", handle_option_selection)

    input_frame.grid_columnconfigure(0, weight=1)
    window.mainloop()


def handle_option_selection(event):
    selected_option = options_menu.get()
    if selected_option == "Attach File":
        attach_file()
    elif selected_option == "Switch Theme":
        set_theme()
    elif selected_option == "Math Challenge":
        start_math_challenge()
    elif selected_option == "View History":
        view_history()
    options_menu.set("Options")


# Welcome Popup
def show_welcome_popup():
    popup = tk.Tk()
    popup.geometry("450x250")
    popup.configure(bg="#4b0082")
    x = (popup.winfo_screenwidth() - 450) // 2
    y = (popup.winfo_screenheight() - 250) // 2
    popup.geometry(f"450x250+{x}+{y}")

    tk.Label(popup, text="Welcome to Triova AI", font=("Consolas", 20, "bold"), fg="#ffffff", bg="#4b0082").pack(pady=20)
    tk.Button(popup, text="Get Started", command=lambda: [popup.destroy(), open_chat_window()], font=("Consolas", 14), bg="#9932cc").pack(pady=20)
    popup.mainloop()


# Start the Application
show_welcome_popup()