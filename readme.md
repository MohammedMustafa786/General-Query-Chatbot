# 🤖 Triova AI - Intelligent Desktop AI Assistant

![Python](https://img.shields.io/badge/Python-3.x-blue.svg)
![Tkinter](https://img.shields.io/badge/GUI-Tkinter-orange.svg)
![Google Gemini](https://img.shields.io/badge/AI-Google%20Gemini-green.svg)
![License](https://img.shields.io/badge/License-MIT-purple.svg)

## 📌 Overview

**Triova AI** is a smart desktop-based AI assistant developed using Python. It integrates Google's Gemini AI model with a modern graphical user interface to provide an interactive chatbot experience.

The application allows users to communicate with AI through text and voice, receive intelligent responses, attach files, maintain chat history, switch themes, and even participate in a built-in mathematical challenge game.

The main goal of this project is to demonstrate the integration of **Artificial Intelligence, Natural Language Processing, Speech Technologies, and Desktop Application Development** into a single user-friendly application.

---

# ✨ Features

## 🧠 AI-Powered Conversations

- Powered by Google's Gemini Generative AI model.
- Provides intelligent and context-aware responses.
- Maintains conversational flow using chat sessions.
- Supports general question answering and knowledge assistance.

---

## 🎤 Voice Interaction

Triova AI supports voice-based communication.

### Voice Input
- Converts user's speech into text.
- Uses Google's Speech Recognition technology.
- Allows hands-free interaction.

### Voice Output
- Converts AI responses into speech.
- Uses Text-To-Speech technology through `pyttsx3`.

---

## 📂 File Attachment Support

Users can attach different types of files:

Supported formats:

- PDF documents
- Images (`.jpg`, `.jpeg`, `.png`)
- Text files

The feature provides a foundation for future document-based AI analysis.

---

## 💬 Chat History

Triova AI stores conversations during the session.

Features:

- Saves user messages.
- Saves AI responses.
- Provides a separate history viewer window.
- Allows users to review previous conversations.

---

## 🎨 Theme Switching

The application supports dynamic interface customization.

Available modes:

- Dark Theme
- Light Theme

Users can switch the appearance according to their preference.

---

## 🧮 Math Challenge Game

Triova AI includes an educational mini-game.

Features:

- Generates random arithmetic questions.
- Includes addition and subtraction problems.
- Provides instant feedback.
- Tracks completion progress.

This feature adds an interactive learning element to the application.

---

# 🏗️ System Architecture

```
                 User
                  |
                  |
        +----------------+
        |  Tkinter GUI   |
        +----------------+
                  |
                  |
        +----------------+
        | Triova AI Core |
        +----------------+
          /      |       \
         /       |        \
        /        |         \
 Gemini API   Speech    Text-To-Speech
    |       Recognition      |
    |           |            |
 AI Model   Voice Input  Voice Output
```

---

# 🛠️ Technologies Used

## Programming Language

- Python 3.x

## Artificial Intelligence

- Google Gemini Generative AI API

## GUI Development

- Tkinter

## Speech Processing

- SpeechRecognition
- PyAudio

## Text-To-Speech

- pyttsx3

## File Processing

- PyMuPDF (`fitz`)
- Pillow (`PIL`)
- pytesseract

## Multithreading

- Python threading module

Used to prevent the GUI from freezing during:

- AI response generation
- Voice processing

---

# 📁 Project Structure

```
Triova-AI/
│
├── triova_ai.py          # Main application file
│
├── requirements.txt      # Required Python packages
│
├── README.md             # Project documentation
│
└── .env                  # API key configuration (not uploaded)
```

---

# ⚙️ Installation & Setup

## 1. Clone the Repository

```bash
git clone https://github.com/yourusername/Triova-AI.git
```

Move into the project directory:

```bash
cd Triova-AI
```

---

## 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate environment:

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

# 🔑 API Configuration

Create a file named:

```
.env
```

Add your Gemini API key:

```
GOOGLE_API_KEY=your_api_key_here
```

Never upload your API key publicly.

---

# ▶️ Running the Application

Execute:

```bash
python triova_ai.py
```

The application will open with a welcome screen and launch the Triova AI chatbot interface.

---

# 🖥️ Application Workflow

1. User launches Triova AI.
2. User enters a text query or provides voice input.
3. User request is processed.
4. Request is sent to Gemini AI.
5. AI generates a response.
6. Response is displayed in the chat window.
7. Optional voice output reads the response aloud.

---

# 📸 Application Features Preview

## Welcome Screen

- User-friendly startup interface.
- Simple navigation into chatbot.

## Chat Interface

- Interactive conversation window.
- User and AI messages displayed separately.

## Additional Tools

- File attachment
- Theme switching
- Voice interaction
- Chat history
- Math challenge

---

# 🚀 Future Enhancements

Possible improvements:

- [ ] Persistent database-based chat storage
- [ ] PDF and image AI analysis
- [ ] User authentication system
- [ ] Multiple language support
- [ ] Better UI using PyQt or CustomTkinter
- [ ] AI-generated summaries
- [ ] Drag and drop file upload
- [ ] Export conversations as PDF
- [ ] Cloud deployment

---

# 🎯 Learning Outcomes

Through this project, the following concepts are demonstrated:

- Artificial Intelligence integration
- Generative AI application development
- API-based communication
- Speech processing
- GUI programming
- Multithreading
- File handling
- User interaction design

---

# 🤝 Contribution

Contributions are welcome.

Steps:

1. Fork the repository.
2. Create a new branch.

```bash
git checkout -b feature-name
```

3. Commit changes.

```bash
git commit -m "Added new feature"
```

4. Push the branch.

```bash
git push origin feature-name
```

5. Create a Pull Request.

---

# 📜 License

This project is licensed under the MIT License.

---

# 👨‍💻 Author

**Your Name**

GitHub:
```
https://github.com/yourusername
```

---

# ⭐ Support

If you like this project, consider giving it a ⭐ on GitHub.