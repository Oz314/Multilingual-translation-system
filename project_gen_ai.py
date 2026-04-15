import customtkinter as ctk
from deep_translator import GoogleTranslator
import threading

ctk.set_appearance_mode("light")

BG_COLOR = "#F5F5F7"
CARD_COLOR = "#FFFFFF"
TEXT_COLOR = "#1D1D1F"
ACCENT = "#007AFF"
BORDER = "#E5E5EA"

class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.geometry("380x650")
        self.title("Translator Pro")
        self.configure(fg_color=BG_COLOR)

        self.last_text = ""
        self.build_ui()

    def build_ui(self):
        frame = ctk.CTkFrame(self, fg_color=BG_COLOR)
        frame.pack(fill="both", expand=True)

        ctk.CTkLabel(frame,
                     text="🌍 Translator",
                     font=("Arial", 24, "bold"),
                     text_color=TEXT_COLOR).pack(pady=20)

        # INPUT
        input_card = ctk.CTkFrame(frame,
                                  fg_color=CARD_COLOR,
                                  corner_radius=20,
                                  border_width=1,
                                  border_color=BORDER)
        input_card.pack(padx=20, pady=10, fill="x")

        self.lang_from = ctk.CTkComboBox(input_card,
                                         values=["auto", "fr", "en", "es", "de", "it"])
        self.lang_from.pack(pady=10, padx=10, fill="x")
        self.lang_from.set("auto")

        self.input_text = ctk.CTkEntry(input_card,
                                      placeholder_text="Type here...")
        self.input_text.pack(pady=10, padx=10, fill="x")

        self.input_text.bind("<KeyRelease>", self.on_typing)

        # OUTPUT
        output_card = ctk.CTkFrame(frame,
                                   fg_color=CARD_COLOR,
                                   corner_radius=20,
                                   border_width=1,
                                   border_color=BORDER)
        output_card.pack(padx=20, pady=10, fill="x")

        self.lang_to = ctk.CTkComboBox(output_card,
                                       values=["fr", "en", "es", "de", "it"])
        self.lang_to.pack(pady=10, padx=10, fill="x")
        self.lang_to.set("en")

        self.output_label = ctk.CTkLabel(output_card,
                                         text="",
                                         wraplength=300,
                                         justify="left")
        self.output_label.pack(pady=20, padx=10)

    # ======================
    # DETECTION RAPIDE
    # ======================
    def on_typing(self, event):
        text = self.input_text.get()

        # évite appels inutiles
        if text == self.last_text:
            return

        self.last_text = text

        # lance traduction en thread
        threading.Thread(target=self.translate, args=(text,), daemon=True).start()

    # ======================
    # TRANSLATE THREAD
    # ======================
    def translate(self, text):
        if not text.strip():
            self.update_output("")
            return

        try:
            translated = GoogleTranslator(
                source=self.lang_from.get(),
                target=self.lang_to.get()
            ).translate(text)

            self.update_output(translated)

        except:
            self.update_output("...")

    # ======================
    # UPDATE UI SAFE
    # ======================
    def update_output(self, text):
        self.after(0, lambda: self.output_label.configure(text=text))


# RUN
app = App()
app.mainloop()