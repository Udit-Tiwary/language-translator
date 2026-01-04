import tkinter as tk
from tkinter import *
from tkinter import ttk, messagebox
from PIL import ImageTk, Image
from googletrans import Translator
from gtts import gTTS
import pyperclip as pc
import os
import speech_recognition as sr
from playsound import playsound

# ------------------ Language Mapping -----------------------
language_codes = {
    'Afrikaans': 'af', 'Albanian': 'sq', 'Arabic': 'ar', 'Armenian': 'hy',
    'Azerbaijani': 'az', 'Basque': 'eu', 'Belarusian': 'be', 'Bengali': 'bn',
    'Bosnian': 'bs', 'Bulgarian': 'bg', 'Catalan': 'ca', 'Cebuano': 'ceb',
    'Chinese': 'zh', 'Corsican': 'co', 'Croatian': 'hr', 'Czech': 'cs',
    'Danish': 'da', 'Dutch': 'nl', 'English': 'en', 'Esperanto': 'eo',
    'Estonian': 'et', 'Filipino': 'tl', 'Finnish': 'fi', 'French': 'fr',
    'Frisian': 'fy', 'Galician': 'gl', 'Georgian': 'ka', 'German': 'de',
    'Greek': 'el', 'Gujarati': 'gu', 'Haitian Creole': 'ht', 'Hausa': 'ha',
    'Hawaiian': 'haw', 'Hebrew': 'he', 'Hindi': 'hi', 'Hmong': 'hmn',
    'Hungarian': 'hu', 'Icelandic': 'is', 'Igbo': 'ig', 'Indonesian': 'id',
    'Irish': 'ga', 'Italian': 'it', 'Japanese': 'ja', 'Javanese': 'jv',
    'Kannada': 'kn', 'Kazakh': 'kk', 'Khmer': 'km', 'Kinyarwanda': 'rw',
    'Korean': 'ko', 'Kurdish': 'ku', 'Kyrgyz': 'ky', 'Lao': 'lo',
    'Latin': 'la', 'Latvian': 'lv', 'Lithuanian': 'lt', 'Luxembourgish': 'lb',
    'Macedonian': 'mk', 'Malagasy': 'mg', 'Malay': 'ms', 'Malayalam': 'ml',
    'Maltese': 'mt', 'Maori': 'mi', 'Marathi': 'mr', 'Mongolian': 'mn',
    'Myanmar': 'my', 'Nepali': 'ne', 'Norwegian': 'no', 'Odia': 'or',
    'Pashto': 'ps', 'Persian': 'fa', 'Polish': 'pl', 'Portuguese': 'pt',
    'Punjabi': 'pa', 'Romanian': 'ro', 'Russian': 'ru', 'Samoan': 'sm',
    'Scots Gaelic': 'gd', 'Serbian': 'sr', 'Sesotho': 'st', 'Shona': 'sn',
    'Sindhi': 'sd', 'Sinhala': 'si', 'Slovak': 'sk', 'Slovenian': 'sl',
    'Somali': 'so', 'Spanish': 'es', 'Sundanese': 'su', 'Swahili': 'sw',
    'Swedish': 'sv', 'Tajik': 'tg', 'Tamil': 'ta', 'Tatar': 'tt',
    'Telugu': 'te', 'Thai': 'th', 'Turkish': 'tr', 'Turkmen': 'tk',
    'Ukrainian': 'uk', 'Urdu': 'ur', 'Uyghur': 'ug', 'Uzbek': 'uz',
    'Vietnamese': 'vi', 'Welsh': 'cy', 'Xhosa': 'xh', 'Yiddish': 'yi',
    'Yoruba': 'yo', 'Zulu': 'zu'
}

# ------------------ GUI Setup -----------------------
root = tk.Tk()
root.title('Language Translator')
root.geometry('1060x660')
root.resizable(False, False)
root.iconphoto(False, PhotoImage(file="resources/icons/translation.png"))

# ------------------ Global Output -----------------------
output_text = ''

# ------------------ Helper Functions -----------------------
def translate():
    text = t1.get("1.0", "end-1c").strip()
    dest_lang = choose_langauge.get()

    if not text:
        messagebox.showerror("Input Error", "Please enter text to translate.")
        return

    lang_code = language_codes.get(dest_lang)
    if not lang_code:
        messagebox.showerror("Language Error", f"Language '{dest_lang}' is not supported.")
        return

    translator = Translator()
    try:
        result = translator.translate(text, dest=lang_code)
        t2.delete(1.0, END)
        t2.insert(END, result.text)
        global output_text
        output_text = result.text
    except Exception as e:
        messagebox.showerror("Translation Error", f"Failed to translate text.\n{e}")

def clear():
    t1.delete(1.0, END)
    t2.delete(1.0, END)

def copy():
    if output_text.strip():
        pc.copy(output_text)
    else:
        messagebox.showwarning("Copy Error", "No translated text to copy.")

def text_to_speech():
    if not output_text.strip():
        messagebox.showerror("Text-to-Speech", "No text available to read aloud.")
        return

    lang = choose_langauge.get()
    lang_code = language_codes.get(lang, 'en')

    try:
        tts = gTTS(text=output_text, lang=lang_code)
        filename = "text_to_speech.mp3"
        if os.path.exists(filename):
            os.remove(filename)
        tts.save(filename)
        playsound(filename)
    except ValueError as ve:
        messagebox.showerror("TTS Error", f"gTTS does not support '{lang}'.\n{ve}")
    except Exception as e:
        messagebox.showerror("TTS Error", f"Could not play speech.\n{e}")

def speech_to_text():
    recognizer = sr.Recognizer()

    try:
        with sr.Microphone() as source:
            messagebox.showinfo("Speak", "Speak now...")
            recognizer.adjust_for_ambient_noise(source, duration=1)
            audio = recognizer.listen(source)
            spoken_text = recognizer.recognize_google(audio)
            t1.insert(END, spoken_text + "\n")
            translate()
    except sr.UnknownValueError:
        messagebox.showerror("Speech Recognition", "Could not understand the audio.")
    except sr.RequestError as e:
        messagebox.showerror("Speech Recognition", f"API unavailable or invalid request.\n{e}")
    except OSError:
        messagebox.showerror("Microphone Error", "No microphone found or it is in use.")

def load_icon(path):
    try:
        img = Image.open(path).resize((32, 32), Image.Resampling.LANCZOS)
        return ImageTk.PhotoImage(img)
    except Exception as e:
        messagebox.showerror("Image Load Error", f"Could not load icon: {path}\n{e}")
        return None

# ------------------ Widgets and Layout -----------------------
img_bg = ImageTk.PhotoImage(Image.open('translator.png'))
Label(root, image=img_bg).place(x=0, y=0)

languages = list(language_codes.keys())

auto_detect = ttk.Combobox(root, values=["Auto Detect"] + languages, font=('Corbel', 20), state='readonly', width=20)
auto_detect.place(x=50, y=140)
auto_detect.current(0)

choose_langauge = ttk.Combobox(root, values=languages, font=('Corbel', 20), state='readonly', width=20)
choose_langauge.place(x=600, y=140)
choose_langauge.current(0)

t1 = Text(root, width=45, height=13, font=('Calibri', 16), relief=RIDGE, borderwidth=0)
t1.place(x=20, y=200)

t2 = Text(root, width=45, height=13, font=('Calibri', 16), relief=RIDGE, borderwidth=0)
t2.place(x=550, y=200)

translate_icon = load_icon("resources/icons/documents.png")
clear_icon = load_icon("resources/icons/eraser.png")
copy_icon = load_icon("resources/icons/copy.png")
tts_icon = load_icon("resources/icons/text_to_speech.png")
voice_icon = load_icon("resources/icons/voice_recognition.png")

Button(root, text=" Translate ", image=translate_icon, compound=RIGHT, font=('Corbel', 20), command=translate, bg='white', borderwidth=0).place(x=40, y=565)
Button(root, text=" Clear ", image=clear_icon, compound=RIGHT, font=('Corbel', 20), command=clear, bg='white', borderwidth=0).place(x=270, y=565)
Button(root, text=" Copy ", image=copy_icon, compound=RIGHT, font=('Corbel', 20), command=copy, bg='white', borderwidth=0).place(x=485, y=565)
Button(root, text=" Read Aloud ", image=tts_icon, compound=RIGHT, font=('Corbel', 20), command=text_to_speech, bg='white', borderwidth=0).place(x=650, y=565)
Button(root, text=" Voice Input ", image=voice_icon, compound=RIGHT, font=('Corbel', 20), command=speech_to_text, bg='white', borderwidth=0).place(x=850, y=565)

root.mainloop()
