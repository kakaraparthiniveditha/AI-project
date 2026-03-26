import streamlit as st
import speech_recognition as sr
import pyttsx3
import datetime
import webbrowser

# ---------- INIT ----------
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

# ---------- VOICE INPUT ----------
def listen():
    r = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            st.info("🎤 Listening...")
            r.adjust_for_ambient_noise(source, duration=1)
            audio = r.listen(source, timeout=5, phrase_time_limit=5)

        text = r.recognize_google(audio, language="en-IN")
        return text.lower()

    except sr.UnknownValueError:
        return "not understood"
    except sr.RequestError:
        return "network error"
    except Exception as e:
        return ""

# ---------- COMMAND PROCESS ----------
def process_command(command):
    if "time" in command:
        time = datetime.datetime.now().strftime("%H:%M:%S")
        speak(f"The time is {time}")
        return f"🕒 Current Time: {time}"

    elif "open google" in command:
        webbrowser.open("https://www.google.com")
        speak("Opening Google")
        return "🌐 Opening Google..."

    elif "open youtube" in command:
        webbrowser.open("https://www.youtube.com")
        speak("Opening YouTube")
        return "📺 Opening YouTube..."

    elif "exit" in command:
        speak("Goodbye!")
        return "👋 Exiting..."

    elif command not in ["", "not understood"]:
        webbrowser.open(f"https://www.google.com/search?q={command}")
        speak("Searching on Google")
        return f"🔍 Searching for: {command}"

    return "❌ Could not understand"

# ---------- UI ----------
st.set_page_config(page_title="Voice Assistant", page_icon="🎤")

st.title("🎤 Voice Assistant")
st.write("Use voice or type your command below 👇")

# Text input fallback (VERY IMPORTANT)
user_input = st.text_input("⌨️ Type your command:")

if st.button("🎙 Speak"):
    command = listen()
    if command == "not understood":
        st.error("❌ Could not understand audio")
    elif command == "network error":
        st.error("🌐 Check internet connection")
    elif command:
        st.success(f"You said: {command}")
        result = process_command(command)
        st.write(result)
    else:
        st.error("⚠️ No voice detected")

# Text command processing
if st.button("🚀 Run Text Command"):
    if user_input:
        st.success(f"You typed: {user_input}")
        result = process_command(user_input.lower())
        st.write(result)
    else:
        st.warning("Please type a command")