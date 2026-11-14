import re
def serach_data(text):
    return re.findall(r"\d{2}\.\d{2}\.(?:\d{4}|\d{2}\b)", text)

def search_time(text):
    return re.findall(r"([^.\d:]\d{2}\.\d{2}[^.\d:]|[^.\d:]\d{2}:\d{2}[^\d:])", text) #доделать

def number_int(text):
    return re.findall(r"-?[0-9]+", text)

def number_double(text):
    return re.findall(r"-?[0-9]+\.[0-9]+", text)

def naturalnae_number(text):
    return re.findall(r"[1-9][0-9]*", text)

def caps(text):
    return re.findall(r"[А-Я]+", text)

def russian(text):
    return re.findall(r"\b\w*[а-яА-Я]\w*[0-9]\w*\b", text)

def bol_bykva(text):
    return re.findall(r"\b[A-ZА-Я]\w*\b", text)

def glasnaya(text):
    return re.findall(r"\b[уеыаоэяиюУЕЫАОЭЯИЮeyuioaEYUIOA]\w*\b", text)

str = "23.11.2025   hfjsfhsihoZZZihfoiw56heiwЯЯЯ 23.12.25 jfdsijfoijsdoi 34.24, jifsjofjsodfj44.23.66."
print(caps(str))

#все сделано до конца