"""
RuleBot-AI - Main Application
Modern Rule-Based Chatbot with Tkinter GUI
"""

import tkinter as tk
from tkinter import filedialog
import threading
import time
import json
import os
from datetime import datetime
import winsound  # Sound effects for Windows

from patterns import match_pattern
from responses import get_response, get_greeting_message

# ─── Optional Features ───
try:
    import pyttsx3
    TTS_AVAILABLE = True
except ImportError:
    TTS_AVAILABLE = False

try:
    import speech_recognition as sr
    STT_AVAILABLE = True
except ImportError:
    STT_AVAILABLE = False


# ═══════════════════════════════════════════════════════════════
# Theme Definitions
# ═══════════════════════════════════════════════════════════════
THEMES = {
    "dark": {
        "name": "Midnight Dark",
        "bg": "#121212",
        "bg_secondary": "#1E1E1E",
        "bg_chat": "#121212",
        "fg": "#E0E0E0",
        "fg_secondary": "#A0A0A0",
        "accent": "#2196F3",
        "accent_hover": "#42A5F5",
        "user_bubble": "#0D47A1",
        "bot_bubble": "#2A2A2A",
        "input_bg": "#1E1E1E",
        "input_border": "#333333",
        "button_bg": "#2196F3",
        "button_hover": "#1976D2",
        "scrollbar": "#333333",
    },
    "ocean": {
        "name": "Deep Ocean",
        "bg": "#0a192f",
        "bg_secondary": "#112240",
        "bg_chat": "#0a192f",
        "fg": "#ccd6f6",
        "fg_secondary": "#8892b0",
        "accent": "#64ffda",
        "accent_hover": "#89ffea",
        "user_bubble": "#1d4ed8",
        "bot_bubble": "#233554",
        "input_bg": "#112240",
        "input_border": "#233554",
        "button_bg": "#0891b2",
        "button_hover": "#06b6d4",
        "scrollbar": "#233554",
    },
    "cyber": {
        "name": "Cyberpunk",
        "bg": "#09090b",
        "bg_secondary": "#18181b",
        "bg_chat": "#09090b",
        "fg": "#f4f4f5",
        "fg_secondary": "#a1a1aa",
        "accent": "#d946ef",
        "accent_hover": "#e879f9",
        "user_bubble": "#86198f",
        "bot_bubble": "#27272a",
        "input_bg": "#18181b",
        "input_border": "#3f3f46",
        "button_bg": "#d946ef",
        "button_hover": "#c026d3",
        "scrollbar": "#3f3f46",
    }
}

class RuleBotAI:
    def __init__(self, root):
        self.root = root
        self.current_theme = "dark"
        self.voice_output_enabled = False
        self.chat_history = []
        self.is_typing = False
        self.tts_engine = None
        self.theme_buttons = []
        
        # Audio Initialization
        if TTS_AVAILABLE:
            try:
                self.tts_engine = pyttsx3.init()
                self.tts_engine.setProperty('rate', 165)
                self.tts_engine.setProperty('volume', 0.9)
            except Exception:
                self.tts_engine = None

        if STT_AVAILABLE:
            self.recognizer = sr.Recognizer()

        self._setup_window()
        self._build_ui()
        self._apply_theme()
        self._show_welcome()

    def _setup_window(self):
        self.root.title("RuleBot-AI | Intelligent Assistant")
        self.root.geometry("800x900")
        self.root.minsize(700, 750)
        self.root.configure(bg="#121212")
        self.root.update_idletasks()
        x = (self.root.winfo_screenwidth() // 2) - 400
        y = (self.root.winfo_screenheight() // 2) - 450
        self.root.geometry(f"800x900+{x}+{y}")

    def _build_ui(self):
        # ── Header ──
        self.header_frame = tk.Frame(self.root, height=75)
        self.header_frame.pack(fill=tk.X)
        self.header_frame.pack_propagate(False)

        # Left: Title/Logo
        left_header = tk.Frame(self.header_frame)
        left_header.pack(side=tk.LEFT, padx=25, pady=15)
        
        # "Icon" Label
        self.icon_label = tk.Label(left_header, text="🤖", font=("Segoe UI Emoji", 26))
        self.icon_label.pack(side=tk.LEFT, padx=(0, 10))

        self.title_label = tk.Label(left_header, text="RuleBot-AI", font=("Segoe UI", 22, "bold"))
        self.title_label.pack(side=tk.LEFT)
        
        self.version_label = tk.Label(left_header, text="v2.0", font=("Segoe UI", 10))
        self.version_label.pack(side=tk.LEFT, pady=(8, 0), padx=(5,0))

        # Right: Status
        right_header = tk.Frame(self.header_frame)
        right_header.pack(side=tk.RIGHT, padx=25)
        self.status_canvas = tk.Canvas(right_header, width=12, height=12, highlightthickness=0)
        self.status_canvas.pack(side=tk.LEFT, padx=(0, 6))
        self.status_dot_id = self.status_canvas.create_oval(1, 1, 11, 11, fill="#4ade80", outline="#4ade80")
        self.status_label = tk.Label(right_header, text="Online", font=("Segoe UI", 10, "bold"))
        self.status_label.pack(side=tk.LEFT)

        # ── Toolbar ──
        self.toolbar = tk.Frame(self.root, height=45)
        self.toolbar.pack(fill=tk.X, padx=15, pady=(5, 0))

        theme_label = tk.Label(self.toolbar, text="Theme:", font=("Segoe UI", 10, "bold"))
        theme_label.pack(side=tk.LEFT, padx=(10, 8))
        self.toolbar_labels = [theme_label]

        for key in THEMES:
            btn = tk.Button(
                self.toolbar, text=THEMES[key]["name"],
                font=("Segoe UI", 9, "bold"), relief=tk.FLAT, cursor="hand2",
                padx=12, pady=4, bd=0, command=lambda t=key: self._change_theme(t),
            )
            btn.pack(side=tk.LEFT, padx=3)
            self.theme_buttons.append(btn)

        tk.Label(self.toolbar, text="|", font=("Segoe UI", 12)).pack(side=tk.LEFT, padx=10)

        # Feature Buttons
        self.voice_out_btn = tk.Button(
            self.toolbar, text="🔊 Voice Out: Off", font=("Segoe UI", 9, "bold"),
            relief=tk.FLAT, cursor="hand2", padx=10, pady=4, bd=0, command=self._toggle_voice
        )
        self.voice_out_btn.pack(side=tk.LEFT, padx=3)

        self.save_btn = tk.Button(
            self.toolbar, text="💾 Save Chat", font=("Segoe UI", 9, "bold"),
            relief=tk.FLAT, cursor="hand2", padx=10, pady=4, bd=0, command=self._save_chat
        )
        self.save_btn.pack(side=tk.LEFT, padx=3)
        
        self.clear_btn = tk.Button(
            self.toolbar, text="🧹 Clear", font=("Segoe UI", 9, "bold"),
            relief=tk.FLAT, cursor="hand2", padx=10, pady=4, bd=0, command=self._clear_chat
        )
        self.clear_btn.pack(side=tk.LEFT, padx=3)

        self.accent_line = tk.Frame(self.root, height=2)
        self.accent_line.pack(fill=tk.X, padx=15, pady=(8, 0))

        # ── Footer ──
        self.footer = tk.Label(
            self.root, text="RuleBot-AI can make mistakes. Consider verifying important information.",
            font=("Segoe UI", 9)
        )
        self.footer.pack(side=tk.BOTTOM, pady=(0, 10))

        # ── Input Area ──
        self.input_outer = tk.Frame(self.root, height=65, bd=0)
        self.input_outer.pack(side=tk.BOTTOM, fill=tk.X, padx=15, pady=(0, 15))
        self.input_outer.pack_propagate(False)

        self.input_frame = tk.Frame(self.input_outer, bd=0)
        self.input_frame.pack(fill=tk.BOTH, expand=True, padx=2, pady=2)

        # Mic Button
        if STT_AVAILABLE:
            self.mic_button = tk.Button(
                self.input_frame, text="🎤", font=("Segoe UI Emoji", 14),
                relief=tk.FLAT, cursor="hand2", padx=10, bd=0, command=self._listen_mic
            )
            self.mic_button.pack(side=tk.LEFT, padx=(5, 0), pady=8)

        self.user_input = tk.Entry(
            self.input_frame, font=("Segoe UI", 13), relief=tk.FLAT, insertwidth=2, bd=0
        )
        self.user_input.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(15, 10), pady=12, ipady=5)
        self.user_input.bind("<Return>", self._on_send)
        self.user_input.insert(0, "Message RuleBot-AI...")
        self.user_input.bind("<FocusIn>", self._on_focus_in)
        self.user_input.bind("<FocusOut>", self._on_focus_out)
        self.user_input.focus_set()

        self.send_button = tk.Button(
            self.input_frame, text="Send 🚀", font=("Segoe UI", 12, "bold"),
            relief=tk.FLAT, cursor="hand2", padx=20, pady=8, bd=0, command=self._on_send
        )
        self.send_button.pack(side=tk.RIGHT, padx=(0, 8), pady=8)

        # ── Typing Indicator ──
        self.typing_label = tk.Label(self.root, text="", font=("Segoe UI", 10, "italic"), anchor=tk.W)
        self.typing_label.pack(side=tk.BOTTOM, fill=tk.X, padx=30, pady=(0, 5))

        # ── Chat Area ──
        chat_container = tk.Frame(self.root)
        chat_container.pack(side=tk.TOP, fill=tk.BOTH, expand=True, padx=15, pady=(10, 5))

        self.chat_display = tk.Text(
            chat_container, wrap=tk.WORD, font=("Segoe UI", 11),
            relief=tk.FLAT, padx=20, pady=20, spacing1=5, spacing3=5,
            state=tk.DISABLED, bd=0, highlightthickness=0
        )
        
        self.scrollbar = tk.Scrollbar(chat_container, command=self.chat_display.yview, width=10)
        self.chat_display.configure(yscrollcommand=self.scrollbar.set)
        self.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)
        self.chat_display.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

    def _play_sound(self, sound_type="send"):
        """Play a subtle notification sound using winsound."""
        try:
            if sound_type == "send":
                winsound.MessageBeep(winsound.MB_ICONASTERISK)
            elif sound_type == "receive":
                winsound.MessageBeep(winsound.MB_OK)
            elif sound_type == "error":
                winsound.MessageBeep(winsound.MB_ICONHAND)
        except Exception:
            pass

    def _on_focus_in(self, event):
        if self.user_input.get() == "Message RuleBot-AI...":
            self.user_input.delete(0, tk.END)
            t = THEMES[self.current_theme]
            self.user_input.configure(fg=t["fg"])

    def _on_focus_out(self, event):
        if not self.user_input.get().strip():
            t = THEMES[self.current_theme]
            self.user_input.insert(0, "Message RuleBot-AI...")
            self.user_input.configure(fg=t["fg_secondary"])

    def _apply_theme(self):
        t = THEMES[self.current_theme]
        self.root.configure(bg=t["bg"])

        # Header
        self.header_frame.configure(bg=t["bg_secondary"])
        for child in self.header_frame.winfo_children():
            child.configure(bg=t["bg_secondary"])
            for grandchild in child.winfo_children():
                grandchild.configure(bg=t["bg_secondary"])
                if isinstance(grandchild, tk.Canvas):
                    grandchild.configure(bg=t["bg_secondary"])

        self.icon_label.configure(fg=t["accent"], bg=t["bg_secondary"])
        self.title_label.configure(fg=t["accent"])
        self.version_label.configure(fg=t["fg_secondary"])
        self.status_label.configure(fg="#4ade80")

        # Toolbar
        self.toolbar.configure(bg=t["bg"])
        for lbl in self.toolbar_labels: lbl.configure(bg=t["bg"], fg=t["fg_secondary"])
        for widget in self.toolbar.winfo_children():
            if isinstance(widget, tk.Label): widget.configure(bg=t["bg"], fg=t["fg_secondary"])

        for btn in self.theme_buttons:
            btn.configure(bg=t["bg_secondary"], fg=t["fg"], activebackground=t["accent"], activeforeground=t["bg"])

        self.voice_out_btn.configure(bg=t["bg_secondary"], fg=t["fg"], activebackground=t["accent"], activeforeground=t["bg"])
        self.save_btn.configure(bg=t["bg_secondary"], fg=t["fg"], activebackground=t["accent"], activeforeground=t["bg"])
        self.clear_btn.configure(bg=t["bg_secondary"], fg=t["fg"], activebackground=t["accent"], activeforeground=t["bg"])

        self.accent_line.configure(bg=t["accent"])

        # Chat
        self.chat_display.configure(bg=t["bg_chat"], fg=t["fg"], insertbackground=t["accent"], selectbackground=t["accent"])
        self.scrollbar.configure(bg=t["scrollbar"], troughcolor=t["bg_chat"], activebackground=t["accent"])

        # Input
        self.typing_label.configure(bg=t["bg"], fg=t["accent"])
        self.input_outer.configure(bg=t["input_border"])
        self.input_frame.configure(bg=t["input_bg"])
        self.user_input.configure(bg=t["input_bg"], fg=t["fg"], insertbackground=t["accent"])
        if self.user_input.get() == "Message RuleBot-AI...":
            self.user_input.configure(fg=t["fg_secondary"])

        if hasattr(self, 'mic_button'):
            self.mic_button.configure(bg=t["input_bg"], fg=t["fg_secondary"], activebackground=t["bg_secondary"])
            
        self.send_button.configure(bg=t["button_bg"], fg="#ffffff", activebackground=t["button_hover"], activeforeground="#ffffff")
        self.footer.configure(bg=t["bg"], fg=t["fg_secondary"])

        # Tag updates for embedded chat bubbles
        self.chat_display.tag_configure("system_msg", font=("Segoe UI", 10, "italic"), foreground=t["fg_secondary"], justify="center")

    def _change_theme(self, theme_name):
        if theme_name in THEMES:
            self.current_theme = theme_name
            self._apply_theme()
            self._add_system_message(f"Theme switched to {THEMES[theme_name]['name']} ✨")

    def _show_welcome(self):
        self._add_system_message("Welcome to RuleBot-AI! 🚀")
        self._add_system_message("I am your intelligent assistant. Try asking me for jokes, time, date, or just chat!")

    def _add_bubble(self, sender, message, is_user=False):
        """Creates a modern chat bubble inside the Text widget."""
        self.chat_display.configure(state=tk.NORMAL)
        t = THEMES[self.current_theme]
        
        # Frame acting as the bubble
        bubble_frame = tk.Frame(self.chat_display, bg=t["bg_chat"])
        
        # Inner content frame for rounded look
        bg_color = t["user_bubble"] if is_user else t["bot_bubble"]
        fg_color = "#FFFFFF" if is_user else t["fg"]
        
        content = tk.Frame(bubble_frame, bg=bg_color, padx=15, pady=10)
        
        # Name and Time
        header_frame = tk.Frame(content, bg=bg_color)
        header_frame.pack(fill=tk.X, anchor="w" if not is_user else "e")
        name_lbl = tk.Label(header_frame, text=sender, font=("Segoe UI", 10, "bold"), bg=bg_color, fg="#888" if not is_user else "#CCC")
        time_lbl = tk.Label(header_frame, text=datetime.now().strftime("%I:%M %p"), font=("Segoe UI", 8), bg=bg_color, fg="#777" if not is_user else "#BBB")
        
        if is_user:
            time_lbl.pack(side=tk.LEFT, padx=(0,10))
            name_lbl.pack(side=tk.RIGHT)
        else:
            name_lbl.pack(side=tk.LEFT, padx=(0,10))
            time_lbl.pack(side=tk.LEFT)

        # Message Text
        msg_lbl = tk.Label(content, text=message, font=("Segoe UI", 12), bg=bg_color, fg=fg_color, wraplength=500, justify="left")
        msg_lbl.pack(anchor="w" if not is_user else "e", pady=(5,0))

        content.pack(side=tk.RIGHT if is_user else tk.LEFT, padx=10, pady=5)
        
        self.chat_display.window_create(tk.END, window=bubble_frame)
        self.chat_display.insert(tk.END, "\n")
        self.chat_display.configure(state=tk.DISABLED)
        self.chat_display.see(tk.END)

    def _add_system_message(self, message):
        self.chat_display.configure(state=tk.NORMAL)
        self.chat_display.insert(tk.END, f"\n{message}\n\n", "system_msg")
        self.chat_display.configure(state=tk.DISABLED)
        self.chat_display.see(tk.END)

    def _on_send(self, event=None):
        user_text = self.user_input.get().strip()
        if not user_text or user_text == "Message RuleBot-AI..." or self.is_typing:
            return

        self.user_input.delete(0, tk.END)
        if user_text.startswith("/"):
            self._handle_command(user_text)
            return

        self._play_sound("send")
        self._add_bubble("You", user_text, is_user=True)
        self.chat_history.append({"role": "user", "message": user_text, "time": datetime.now().isoformat()})

        threading.Thread(target=self._process_response, args=(user_text,), daemon=True).start()

    def _process_response(self, user_text):
        self.is_typing = True
        
        frames = ["RuleBot is typing", "RuleBot is typing.", "RuleBot is typing..", "RuleBot is typing..."]
        for i in range(7):
            self.root.after(0, lambda d=frames[i % 4]: self.typing_label.configure(text=f"  {d}"))
            time.sleep(0.15)

        category, match = match_pattern(user_text)
        response = get_response(category, user_text)

        self.root.after(0, lambda: self.typing_label.configure(text=""))
        self.root.after(0, lambda: self._play_sound("receive"))
        self.root.after(0, lambda: self._add_bubble("RuleBot-AI", response, is_user=False))

        self.chat_history.append({"role": "bot", "message": response, "time": datetime.now().isoformat()})

        if self.voice_output_enabled and self.tts_engine:
            try:
                import re
                clean = re.sub(r'[^\x00-\x7F]+', '', response)
                self.tts_engine.say(clean)
                self.tts_engine.runAndWait()
            except Exception:
                pass

        if category == "farewell":
            self.root.after(2500, self.root.quit)

        self.is_typing = False

    def _listen_mic(self):
        if not STT_AVAILABLE:
            self._add_system_message("Microphone support requires SpeechRecognition and PyAudio.")
            return
        
        self.mic_button.configure(fg="#ef4444")  # Red for listening
        self.root.update()
        
        def recognize():
            try:
                with sr.Microphone() as source:
                    self.recognizer.adjust_for_ambient_noise(source, duration=0.5)
                    self._play_sound("send")
                    self.typing_label.configure(text="  Listening... Speak now.")
                    audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=10)
                    
                    self.typing_label.configure(text="  Recognizing...")
                    text = self.recognizer.recognize_google(audio)
                    
                    self.root.after(0, lambda: self.user_input.delete(0, tk.END))
                    self.root.after(0, lambda: self.user_input.insert(0, text))
                    self.root.after(0, self._on_send)
                    
            except sr.WaitTimeoutError:
                self.root.after(0, lambda: self._add_system_message("Listening timed out. No speech detected."))
            except sr.UnknownValueError:
                self.root.after(0, lambda: self._add_system_message("Sorry, I didn't catch that."))
            except Exception as e:
                self.root.after(0, lambda: self._add_system_message(f"Microphone error: {e}"))
            finally:
                self.root.after(0, lambda: self.mic_button.configure(fg=THEMES[self.current_theme]["fg_secondary"]))
                self.root.after(0, lambda: self.typing_label.configure(text=""))

        threading.Thread(target=recognize, daemon=True).start()

    def _handle_command(self, command):
        cmd = command.lower().strip()
        if cmd.startswith("/theme"):
            parts = cmd.split()
            if len(parts) > 1 and parts[1] in THEMES: self._change_theme(parts[1])
        elif cmd == "/save": self._save_chat()
        elif cmd == "/clear": self._clear_chat()
        else: self._add_system_message("Unknown command. Try: /theme, /save, /clear")

    def _clear_chat(self):
        self.chat_display.configure(state=tk.NORMAL)
        self.chat_display.delete(1.0, tk.END)
        self.chat_display.configure(state=tk.DISABLED)
        self._show_welcome()

    def _toggle_voice(self):
        if self.voice_output_enabled:
            self.voice_output_enabled = False
            self.voice_out_btn.configure(text="🔊 Voice Out: Off")
        else:
            if TTS_AVAILABLE and self.tts_engine:
                self.voice_output_enabled = True
                self.voice_out_btn.configure(text="🔊 Voice Out: On")
            else:
                self._add_system_message("Voice out not available. Install: pip install pyttsx3")

    def _save_chat(self):
        if not self.chat_history:
            self._add_system_message("No messages to save!")
            return
        try:
            filename = filedialog.asksaveasfilename(
                defaultextension=".json", filetypes=[("JSON", "*.json")],
                initialfile=f"rulebot_chat_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            )
            if filename:
                with open(filename, "w", encoding="utf-8") as f:
                    json.dump({"chatbot": "RuleBot-AI", "messages": self.chat_history}, f, indent=2)
                self._add_system_message(f"Chat saved to {os.path.basename(filename)}")
        except Exception as e:
            self._add_system_message(f"Save failed: {e}")

def main():
    root = tk.Tk()
    app = RuleBotAI(root)
    root.mainloop()

if __name__ == "__main__":
    main()
