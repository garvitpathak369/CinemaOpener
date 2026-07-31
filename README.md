# 🎬 CinemaOpener (Grandpa's Cinema)

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Platform](https://img.shields.io/badge/platform-windows%20%7C%20macos%20%7C%20linux-lightgrey.svg)]()

A lightweight desktop application built using Python and Tkinter designed to make search-and-play streaming incredibly simple and accessible. Designed with elderly or accessibility-focused users in mind, a single search query triggers search pages for **Netflix**, **Amazon Prime Video**, and **JioCinema** simultaneously.

It leverages native desktop application URI schemes (falling back to web browsers if the apps aren't installed) and provides voice feedback via Text-to-Speech (TTS).

---

## ✨ Features

- **🔍 Multi-Platform Search**: Instantly searches for your favorite movie or TV series across Netflix, Amazon Prime Video, and JioCinema all at once.
- **🚀 Smart URI Launching**:
  - Attempts to launch native desktop apps first (e.g. `netflix://`, `primevideo://`, `jiocinema://`).
  - Gracefully falls back to search queries in your default web browser if local apps are missing.
- **🗣️ Voice Feedback**: Integrated Text-to-Speech (TTS) engine (`pyttsx3`) that reads out search queries, assisting visually impaired or elderly users.
- **🎯 Accessibility-First GUI**:
  - Distraction-free, high-contrast Dark Mode (Netflix-inspired `#e50914` and `#000000` color scheme).
  - Large, readable typography (Helvetica).
  - Text input automatically focuses on launch and supports searching via the **Enter** key for quick operation.

---

## 🛠️ Requirements & Installation

### 1. Prerequisites
Ensure you have **Python 3.x** installed on your system.

### 2. Dependency Setup
Install the required Text-to-Speech library:

```bash
pip install pyttsx3
```

*Note for Windows users: If you run into issues with the voice engine, you may also need to install `pypiwin32`:*
```bash
pip install pypiwin32
```

### 3. Running the Application
Clone the repository, navigate to the folder, and run:

```bash
python app.py
```

---

## 🚀 How It Works

1. Launch the application. The search bar is automatically focused.
2. Enter the name of the movie or series (e.g., *Stranger Things*, *Inception*).
3. Press **Enter** or click the **Search & Play** button.
4. The voice assistant announces: *"Searching for [Movie Name]. Opening apps."*
5. Netflix, Prime Video, and JioCinema open their search pages sequentially (with a 1-second delay to ensure smooth loading).

---

## 📂 File Structure

```
CinemaOpener/
├── app.py          # Main application code (Tkinter UI + logic)
├── README.md       # Project documentation
└── .gitignore      # Git exclusion patterns
```

---

## 📄 License

This project is licensed under the MIT License. Feel free to use and modify it!
