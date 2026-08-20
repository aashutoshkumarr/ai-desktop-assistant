import datetime
import webbrowser

import text_to_speech
import weather


def perform_action(data: str) -> str | None:
    user_data = (data or "").lower().strip()

    if not user_data:
        return None

    if "what is your name" in user_data:
        response = "My name is Virtual Assistant"
    elif "hello" in user_data:
        response = "Hello, how are you?"
    elif "good morning" in user_data:
        response = "Good morning, Sir"
    elif "what time is it" in user_data:
        current_time = datetime.datetime.now().strftime("%H:%M")
        response = f"The current time is {current_time}"
    elif "shutdown" in user_data or "exit" in user_data:
        response = "Okay Sir, goodbye!"
    elif "play music" in user_data:
        webbrowser.open("https://www.youtube.com/watch?v=3JZ_D3ELwOQ")
        response = "Playing music on YouTube"
    elif "open google" in user_data:
        webbrowser.open("https://www.google.com")
        response = "Opening Google"
    elif "open youtube" in user_data:
        webbrowser.open("https://www.youtube.com")
        response = "Opening YouTube"
    elif "weather" in user_data:
        response = f"The current weather is {weather.weather()}"
    else:
        response = "Sorry, I didn't understand that. Please try again."

    text_to_speech.text_to_speech(response)
    return response


# Backward-compatible alias for the original project.
Action = perform_action
