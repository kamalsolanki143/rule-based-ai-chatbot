# InternBot - Rule Based AI Chatbot

print("🤖 InternBot: Hello! I am InternBot.")
print("🤖 InternBot: Type 'bye', 'exit', or 'quit' to end the conversation.\n")

while True:
    user_input = input("You: ").strip().lower()

    # Exit Intent
    if user_input in [
        "bye", "exit", "quit",
        "alvida", "band karo",
        "अलविदा", "बंद करो"
    ]:
        if any('\u0900' <= ch <= '\u097F' for ch in user_input) or user_input in ["alvida", "band karo"]:
            print("🤖 InternBot: अलविदा! आपका दिन शुभ हो।")
        else:
            print("🤖 InternBot: Goodbye! Have a great day.")
        break

    # Greeting Intent
    elif user_input in [
        "hello", "hi", "hey", "good morning", "good evening"
    ]:
        print("🤖 InternBot: Hello! How can I help you?")

    elif user_input in [
        "namaste", "namaskar", "नमस्ते", "नमस्कार"
    ]:
        print("🤖 InternBot: नमस्ते! मैं आपकी कैसे सहायता कर सकता हूँ?")

    # Wellbeing Intent
    elif user_input in [
        "how are you", "how are you doing"
    ]:
        print("🤖 InternBot: I am doing great! Thank you for asking.")

    elif user_input in [
        "kaise ho", "aap kaise ho",
        "कैसे हो", "आप कैसे हो"
    ]:
        print("🤖 InternBot: मैं बिल्कुल ठीक हूँ। धन्यवाद!")

    # Name Intent
    elif user_input in [
        "your name", "who are you"
    ]:
        print("🤖 InternBot: I am InternBot, a rule-based AI chatbot.")

    elif user_input in [
        "tumhara naam kya hai",
        "तुम्हारा नाम क्या है"
    ]:
        print("🤖 InternBot: मेरा नाम InternBot है।")

    # Help Intent
    elif user_input in [
        "help", "what can you do"
    ]:
        print("🤖 InternBot: I can answer basic questions and have simple conversations.")

    elif user_input in [
        "madad", "kya kar sakte ho",
        "मदद", "क्या कर सकते हो"
    ]:
        print("🤖 InternBot: मैं सामान्य प्रश्नों के उत्तर दे सकता हूँ।")

    # Thanks Intent
    elif user_input in [
        "thanks", "thank you"
    ]:
        print("🤖 InternBot: You're welcome!")

    elif user_input in [
        "shukriya", "dhanyawad",
        "शुक्रिया", "धन्यवाद"
    ]:
        print("🤖 InternBot: आपका स्वागत है!")

    # Project Intent
    elif user_input in [
        "what is this project",
        "project details"
    ]:
        print("🤖 InternBot: This is a bilingual rule-based AI chatbot built using Python.")

    elif user_input in [
        "ye project kya hai",
        "यह प्रोजेक्ट क्या है"
    ]:
        print("🤖 InternBot: यह Python में बनाया गया एक bilingual rule-based AI chatbot है।")

    # Fallback Response
    else:
        is_hindi = (
            any('\u0900' <= ch <= '\u097F' for ch in user_input)
            or any(word in user_input for word in [
                "kaise", "namaste", "madad", "shukriya", "dhanyawad"
            ])
        )

        if is_hindi:
            print("🤖 InternBot: क्षमा करें, मैं इसे अभी समझ नहीं पाया।")
        else:
            print("🤖 InternBot: Sorry, I don't understand that yet.")