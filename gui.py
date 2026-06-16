import customtkinter as ctk
import threading
import time
import psutil
import math
import tkinter as tk
import pythoncom  # << Add this for COM initialization

from voice.listener import listen
from brain.command_processor import process_command
from voice.speaker import speak

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class NovaGUI(ctk.CTk):

    def __init__(self):
        super().__init__()

        self.title("Nova AI - Smart Voice Assistant")
        self.geometry("650x750")
        self.resizable(True, True)

        # ================= MAIN CONTAINER =================
        self.main_container = ctk.CTkFrame(self, fg_color="transparent")
        self.main_container.pack(expand=True, fill="both", padx=20, pady=10)

        # ================= TITLE =================
        title = ctk.CTkLabel(
            self.main_container,
            text="👩‍💻 NOVA AI - Smart Voice Assistant",
            font=("Arial", 28, "bold")
        )
        title.pack(pady=(0, 10))

        # ================= AI CORE =================
        self.canvas_frame = ctk.CTkFrame(self.main_container, width=200, height=200)
        self.canvas_frame.pack(pady=5)

        self.canvas = tk.Canvas(
            self.canvas_frame, width=200, height=200, bg="#1a1a1a", highlightthickness=0
        )
        self.canvas.pack(expand=True, fill="both")
        self.angle = 0
        self.circle = self.canvas.create_oval(30, 30, 170, 170, outline="#3B8ED0", width=4)

        # ================= WAVEFORM =================
        self.wave_canvas = tk.Canvas(
            self.main_container, width=400, height=50, bg="#1a1a1a", highlightthickness=0
        )
        self.wave_canvas.pack(pady=5)

        # ================= STATUS & STATS =================
        self.status_label = ctk.CTkLabel(
            self.main_container, text="Status: Idle", font=("Arial", 16, "italic"), text_color="#3B8ED0"
        )
        self.status_label.pack(pady=2)

        self.stats_label = ctk.CTkLabel(self.main_container, text="CPU: --   RAM: --", font=("Arial", 12))
        self.stats_label.pack(pady=2)

        # ================= COMMAND HISTORY =================
        self.output = ctk.CTkTextbox(self.main_container, width=520)
        self.output.pack(expand=True, fill="both", pady=10)

        # ================= BUTTON =================
        self.listen_btn = ctk.CTkButton(
            self.main_container,
            text="🎤 Start Listening",
            font=("Arial", 16, "bold"),
            height=45,
            command=self.trigger_nova
        )
        self.listen_btn.pack(pady=(0, 10), fill="x")

        self.listening = False

        # Start background threads
        threading.Thread(target=self.animate_core, daemon=True).start()
        threading.Thread(target=self.animate_wave, daemon=True).start()
        threading.Thread(target=self.update_stats, daemon=True).start()

    # ================= LOGGING =================
    def log(self, text):
        self.output.insert("end", text + "\n")
        self.output.see("end")

    # ================= SPEAK =================
    def speak_gui(self, text):
        self.status_label.configure(text="Status: Speaking...", text_color="#A29BFE")
        self.log(f"Nova: {text}")
        speak(text)
        # After speaking, return to listening
        self.status_label.configure(text="Status: 🎙️ Listening...", text_color="#2ECC71")

    # ================= CORE LOGIC =================
    def trigger_nova(self):
        if not self.listening:
            self.listening = True
            threading.Thread(target=self.listen_loop, daemon=True).start()

    def listen_loop(self):
        # Initialize COM for this thread (required for pycaw)
        pythoncom.CoInitialize()

        try:
            # Say "Initializing Nova"
            self.status_label.configure(text="Status: Initializing...", text_color="#F1C40F")
            self.speak_gui("Initializing Nova")

            while self.listening:
                # Show listening for wake word
                self.status_label.configure(text="Status: 🎙️ Listening for wake word...", text_color="#2ECC71")

                command = listen()
                if not command:
                    self.status_label.configure(text="Status: ⌛ Waiting for voice...", text_color="#3B8ED0")
                    time.sleep(0.5)
                    continue

                self.log(f"You: {command}")
                command = command.lower()

                # --- Wake word detection ---
                if "nova" in command:
                    self.speak_gui("How may I assist you?")

                    # Listen for actual command after wake word
                    command = listen()
                    if command:
                        self.log(f"You: {command}")
                        self.status_label.configure(text="Status: 🧠 Thinking...", text_color="#E74C3C")
                        process_command(command, self.speak_gui)
                    else:
                        self.status_label.configure(text="Status: ⌛ Waiting for voice...", text_color="#3B8ED0")
                else:
                    # Ignore everything that isn't the wake word
                    self.status_label.configure(text="Status: 🎙️ Say 'Nova' to activate...", text_color="#3B8ED0")

                time.sleep(0.5)
        finally:
            # Uninitialize COM when thread exits
            pythoncom.CoUninitialize()

    # ================= ANIMATIONS & STATS =================
    def animate_core(self):
        while True:
            glow = 3 + abs(math.sin(self.angle)) * 5
            self.canvas.itemconfig(self.circle, width=glow)
            self.angle += 0.1
            time.sleep(0.05)

    def animate_wave(self):
        while True:
            self.wave_canvas.delete("all")
            w, h = 400, 50
            wave_height = 25 if "Listening" in self.status_label.cget("text") else 10
            for x in range(0, w, 10):
                y = h / 2 + math.sin((x + time.time() * 200) * 0.05) * wave_height
                self.wave_canvas.create_line(x, h / 2, x, y, fill="#3B8ED0", width=2)
            time.sleep(0.05)

    def update_stats(self):
        while True:
            cpu = psutil.cpu_percent()
            ram = psutil.virtual_memory().percent
            self.stats_label.configure(text=f"CPU: {cpu}%    RAM: {ram}%")
            time.sleep(2)


if __name__ == "__main__":
    app = NovaGUI()
    app.mainloop()