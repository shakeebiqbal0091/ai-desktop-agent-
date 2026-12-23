import webbrowser
import os
import time
import urllib.parse

def open_youtube():
    """Open YouTube in browser"""
    webbrowser.open("https://www.youtube.com")
    return "YouTube opened successfully."

# def search_youtube(query):
#     encoded_query = urllib.parse.quote(query)
#     url = f"https://www.youtube.com/results?search_query={encoded_query}"
#     webbrowser.open(url)
#     return f"Searching YouTube for {query}"

def open_whatsapp():
    """Open WhatsApp Web"""
    webbrowser.open("https://web.whatsapp.com")
    return "WhatsApp Web opened successfully."

def open_google():
    """Open Google"""
    webbrowser.open("https://www.google.com")
    return "Google opened successfully."

def open_netflix():
    """Open Netflix"""
    webbrowser.open("https://www.netflix.com")
    return "Netflix open successfully"

def open_chatgpt():
    """Open Chatgpt"""
    webbrowser.open("https://chatgpt.com/")
    return "Chatgpt open successfully"

def open_facebook():
    """open facebook"""
    webbrowser.open("https://www.facebook.com/")
    return "Facebook open successfully"

def open_instagram():
    """open instagram"""
    webbrowser.open("https://www.instagram.com/")
    return "Instagram open successfully"
  
def send_message(name: str, message: str):
    """
    Simulated message sending
    (Later we will automate WhatsApp / system apps)
    """
    time.sleep(1)
    return f"Message sent to {name}: {message}"

