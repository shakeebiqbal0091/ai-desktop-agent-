from tools import (
    open_youtube,
    open_whatsapp,
    open_google,
    open_netflix,
    open_chatgpt,
    open_facebook,
    open_instagram,
    send_message
)

def handle_command(command: str):
    command = command.lower()
    
    if "open youtube" in command:
        return open_youtube()

    elif "open whatsapp" in command:
        return open_whatsapp()

    elif "open google" in command:
        return open_google()

    elif "open netflix" in command:
        return open_netflix()
    
    elif "open chatgpt" in command:
        return open_chatgpt()
    
    elif "open facebook" in command:
        return open_facebook()

    elif 'open instagram' in command:
        return open_instagram()

    

    elif "send message" in command:
        # Example: send message to Ali Hello
        return send_message("Ali", "Hello")

    else:
        return "Sorry, I don't understand that command yet."
