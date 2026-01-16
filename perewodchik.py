import tkinter as tk
import ttkbootstrap as ttk
from deep_translator import GoogleTranslator
from tkinter import messagebox

def translate_command():
    global first_choise_languich
    first_choise_languich_get = first_choise_languich.get()
    print(first_choise_languich_get)
    try:
        jasuk = languagee [first_choise_languich_get]
        second_Text.delete('0.0', tk.END)
        second_choise_languich_get = second_choise_languich.get()
        jasuk_2 = languagee[second_choise_languich_get]
    except KeyError:
        messagebox.showerror(title='ERROR', message='bruh, you cant translate this')
    first_Text_get = first_Text.get('0.0', tk.END)
    f1_jasuk_s2_jasuk = GoogleTranslator(source=jasuk, target=jasuk_2)
    perewedenuy_Text = f1_jasuk_s2_jasuk.translate(first_Text_get)
    second_Text.insert('0.0', perewedenuy_Text)



okno = tk.Tk()
okno.geometry('550x323')
okno.resizable(False,False)
okno.title('perewod')
first_Text = tk.Text(okno, width=45, height=7)
first_Text.place(x=10,y=10)
second_Text = tk.Text(okno, width=45, height=7)
second_Text.place(x=10,y=185)
language = []
languagee = {'auto':'auto', 'afrikaans': 'af', 'albanian': 'sq', 'amharic': 'am', 'arabic': 'ar', 'armenian': 'hy', 'assamese': 'as',
     'aymara': 'ay', 'azerbaijani': 'az', 'bambara': 'bm', 'basque': 'eu', 'belarusian': 'be', 'bengali': 'bn',
     'bhojpuri': 'bho', 'bosnian': 'bs', 'bulgarian': 'bg', 'catalan': 'ca', 'cebuano': 'ceb', 'chichewa': 'ny',
     'chinese (simplified)': 'zh-CN', 'chinese (traditional)': 'zh-TW', 'corsican': 'co', 'croatian': 'hr',
     'czech': 'cs', 'danish': 'da', 'dhivehi': 'dv', 'dogri': 'doi', 'dutch': 'nl', 'english': 'en', 'esperanto': 'eo',
     'estonian': 'et', 'ewe': 'ee', 'filipino': 'tl', 'finnish': 'fi', 'french': 'fr', 'frisian': 'fy',
     'galician': 'gl', 'georgian': 'ka', 'german': 'de', 'greek': 'el', 'guarani': 'gn', 'gujarati': 'gu',
     'haitian creole': 'ht', 'hausa': 'ha', 'hawaiian': 'haw', 'hebrew': 'iw', 'hindi': 'hi', 'hmong': 'hmn',
     'hungarian': 'hu', 'icelandic': 'is', 'igbo': 'ig', 'ilocano': 'ilo', 'indonesian': 'id', 'irish': 'ga',
     'italian': 'it', 'japanese': 'ja', 'javanese': 'jw', 'kannada': 'kn', 'kazakh': 'kk', 'khmer': 'km',
     'kinyarwanda': 'rw', 'konkani': 'gom', 'korean': 'ko', 'krio': 'kri', 'kurdish (kurmanji)': 'ku',
     'kurdish (sorani)': 'ckb', 'kyrgyz': 'ky', 'lao': 'lo', 'latin': 'la', 'latvian': 'lv', 'lingala': 'ln',
     'lithuanian': 'lt', 'luganda': 'lg', 'luxembourgish': 'lb', 'macedonian': 'mk', 'maithili': 'mai',
     'malagasy': 'mg', 'malay': 'ms', 'malayalam': 'ml', 'maltese': 'mt', 'maori': 'mi', 'marathi': 'mr',
     'meiteilon (manipuri)': 'mni-Mtei', 'mizo': 'lus', 'mongolian': 'mn', 'myanmar': 'my', 'nepali': 'ne',
     'norwegian': 'no', 'odia (oriya)': 'or', 'oromo': 'om', 'pashto': 'ps', 'persian': 'fa', 'polish': 'pl',
     'portuguese': 'pt', 'punjabi': 'pa', 'quechua': 'qu', 'romanian': 'ro', 'russian': 'ru', 'samoan': 'sm',
     'sanskrit': 'sa', 'scots gaelic': 'gd', 'sepedi': 'nso', 'serbian': 'sr', 'sesotho': 'st', 'shona': 'sn',
     'sindhi': 'sd', 'sinhala': 'si', 'slovak': 'sk', 'slovenian': 'sl', 'somali': 'so', 'spanish': 'es',
     'sundanese': 'su', 'swahili': 'sw', 'swedish': 'sv', 'tajik': 'tg', 'tamil': 'ta', 'tatar': 'tt', 'telugu': 'te',
     'thai': 'th', 'tigrinya': 'ti', 'tsonga': 'ts', 'turkish': 'tr', 'turkmen': 'tk', 'twi': 'ak', 'ukrainian': 'uk',
     'urdu': 'ur', 'uyghur': 'ug', 'uzbek': 'uz', 'vietnamese': 'vi', 'welsh': 'cy', 'xhosa': 'xh', 'yiddish': 'yi',
     'yoruba': 'yo', 'zulu': 'zu'}

for languagee_for in languagee:
    language.append(languagee_for)

first_choise_languich = ttk.Combobox(okno, values=language, state='readonly')
language.remove('auto')
first_choise_languich.place(x=395, y=10)
second_choise_languich = ttk.Combobox(okno, values=language, state='readonly')
second_choise_languich.place(x=395, y=185)
translate_button = tk.Button(okno, text='↓',width=12, height=3, bg='white', command=translate_command)
translate_button.place(x=155, y=134)
okno.mainloop()