import tkinter as tk
from tkinter import font
import subprocess
import time
import urllib.parse
import pyttsx3

# ========================================================
# 1. SETUP PC VOICE
# ========================================================
try:
    engine = pyttsx3.init()
    engine.setProperty('rate', 150)
except:
    engine = None

def speak(text):
    if engine:
        engine.say(text)
        engine.runAndWait()

# ========================================================
# 2. APP LAUNCHING LOGIC
# ========================================================
def launch_app(app_name, local_uri, web_url, movie_name):
    print(f"[PC LOG] Trying to open {app_name}...")
    try:
        subprocess.Popen(['start', '', local_uri], shell=True)
    except Exception:
        print(f"[PC LOG] {app_name} app not found. Opening web browser instead.")
        subprocess.Popen(['start', '', web_url], shell=True)

def open_movie_apps(movie_name):
    print(f"\n[PC LOG] Opening apps for: {movie_name}")
    speak(f"Searching for {movie_name}. Opening apps.")
    
    launch_app("Netflix", f"netflix://search?q={urllib.parse.quote(movie_name)}", f"https://www.netflix.com/search?q={urllib.parse.quote(movie_name)}", movie_name)
    time.sleep(1)
    
    launch_app("Prime Video", f"primevideo://search?phrase={urllib.parse.quote(movie_name)}", f"https://www.primevideo.com/search/?phrase={urllib.parse.quote(movie_name)}", movie_name)
    time.sleep(1)
    
    launch_app("JioCinema", f"jiocinema://search?q={urllib.parse.quote(movie_name)}", f"https://www.jiocinema.com/search?q={urllib.parse.quote(movie_name)}", movie_name)

# ========================================================
# 3. DESKTOP GRAPHICAL USER INTERFACE (GUI)
# ========================================================
class CinemaApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Grandpa's Cinema")
        self.root.geometry("500x350")
        self.root.configure(bg="#000000")

        # Title
        title_font = font.Font(family="Helvetica", size=24, weight="bold")
        title = tk.Label(root, text="🎬 Grandpa's Cinema", font=title_font, bg="#000000", fg="#e50914")
        title.pack(pady=30)

        # Instructions
        instr_font = font.Font(family="Helvetica", size=14)
        instr = tk.Label(root, text="Type the name of the movie or series:", font=instr_font, bg="#000000", fg="#ffffff")
        instr.pack(pady=10)

        # Text Input Box
        self.entry_font = font.Font(family="Helvetica", size=18)
        self.movie_entry = tk.Entry(root, font=self.entry_font, width=25, justify="center", bg="#333333", fg="#ffffff", insertbackground="#ffffff")
        self.movie_entry.pack(pady=10)
        self.movie_entry.bind('<Return>', self.process_input) # Pressing Enter triggers search
        self.movie_entry.focus() # Automatically clicks the text box

        # Search Button
        btn_font = font.Font(family="Helvetica", size=16, weight="bold")
        search_btn = tk.Button(root, text="Search & Play", font=btn_font, bg="#e50914", fg="#ffffff", width=15, height=1, command=self.process_input)
        search_btn.pack(pady=20)

    def process_input(self, event=None):
        movie_name = self.movie_entry.get().strip()
        if movie_name:
            # Clear the box and open the apps
            self.movie_entry.delete(0, tk.END)
            open_movie_apps(movie_name)

# ========================================================
# 4. RUN THE APP
# ========================================================
if __name__ == '__main__':
    print("[PC LOG] Desktop App is running...")
    root = tk.Tk()
    app = CinemaApp(root)
    root.mainloop()