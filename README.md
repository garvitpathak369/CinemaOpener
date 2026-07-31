# 🎬 CinemaOpener (Grandpa's Cinema)

A desktop application designed to make searching and playing movies/series incredibly simple and accessible. With a single search query, the app opens search pages for **Netflix**, **Amazon Prime Video**, and **JioCinema** simultaneously—using their native desktop apps (if installed) or automatically falling back to web browsers. It also features voice feedback using Text-to-Speech (TTS).

---

## ✨ Features

- **Multi-Platform Search**: Searches for movies or TV series across Netflix, Amazon Prime Video, and JioCinema all at once.
- **Smart Launching**: Attempts to open native desktop applications first (using custom URI schemes) and falls back to web browser search pages if the apps are not installed.
- **Voice Feedback**: Uses PyTTSx3 text-to-speech to read out confirmation actions, making it easy for elderly users (like Grandpa!) or visually impaired individuals.
- **Clean UI**: A high-contrast, distraction-free red-and-black interface inspired by cinema themes.

---

## 🛠️ Requirements & Installation

### 1. Prerequisites
Ensure you have **Python 3.x** installed. You will also need `pyttsx3` for text-to-speech functionality:

```bash
pip install pyttsx3
```

### 2. Running the App
Run the following command in your terminal/command prompt:

```bash
python app.py
```

---

## 🚀 How It Works

1. Enter the name of the movie or series you want to search.
2. Click **Search & Play** or press **Enter**.
3. The app will speak aloud to confirm, then immediately trigger search queries in new tabs or app instances.
