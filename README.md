# 🧙‍♂️ Hagrid - Your Personal Voice Assistant

Hagrid is a Python-based voice assistant that can recognize your voice, answer queries, open applications, tell jokes, take screenshots, and much more.  
It is built using **speech recognition, text-to-speech, and automation libraries** in Python.  

---

## 🚀 Features

- 🎙️ **Speech Recognition**: Listens to voice commands
- 🗣️ **Text-to-Speech**: Responds in natural voice
- 📖 **Wikipedia Search**: Provides quick summaries
- ⏰ **Tells Time & Date**
- 😂 **Tells Jokes**
- 📸 **Takes Screenshots**
- 📚 **Dictionary Support** (word meanings)
- 🖥️ **Opens Applications** (Notepad, Calculator, CMD)
- 🌐 **Opens Websites** (Google, YouTube, GitHub, StackOverflow, WhatsApp Web, Spotify, etc.)
- 💻 **System Control** (shutdown, restart, lock)
- 🗂️ **File Explorer Access** (C, D, E drives)
- 👋 **Exit Command** (`sleep`)

---

## 🛠️ Tools & Libraries Used

- **[pyttsx3](https://pypi.org/project/pyttsx3/)** → Text-to-speech conversion  
- **[SpeechRecognition](https://pypi.org/project/SpeechRecognition/)** → Speech to text  
- **[PyAudio](https://pypi.org/project/PyAudio/)** → Required for microphone input  
- **[Wikipedia](https://pypi.org/project/wikipedia/)** → Fetches Wikipedia summaries  
- **[PyJokes](https://pypi.org/project/pyjokes/)** → Generates random jokes  
- **[PyAutoGUI](https://pypi.org/project/PyAutoGUI/)** → Screenshot feature  
- **[PyDictionary](https://pypi.org/project/PyDictionary/)** → Dictionary meanings  
- **OS / Webbrowser / Datetime / Time** → System utilities  

---

## 📥 Installation

1. Clone the repo:
   ```bash
   git clone https://github.com/<your-username>/Hagrid-Voice-Assistant.git
   cd Hagrid-Voice-Assistant
Install dependencies:

bash
Copy code
pip install -r requirements.txt
Run the assistant:

bash
Copy code
python hagrid_assistant.py
🎤 Usage
Say "Wikipedia Albert Einstein" → Hagrid gives a summary

Say "Open Google" → Opens Google in browser

Say "Tell me a joke" → Hagrid tells a random joke

Say "Meaning of artificial" → Hagrid tells the meaning

Say "Take screenshot" → Saves a screenshot as screenshot.png

Say "Shutdown" → Shuts down your system

📌 Future Improvements
🌦️ Weather updates (API integration)

📰 Real-time News headlines (API integration)

📧 Email sending support

📝 Notes & reminders system

🎶 Music player integration (Spotify/YT automation)

🤖 Better NLP with GPT integration

👨‍💻 Author
Ayush Das

yaml
Copy code
