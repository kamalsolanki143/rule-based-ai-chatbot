# rule-based-ai-chatbot

# 🤖 InternBot

InternBot is a bilingual rule-based AI chatbot developed in Python. The chatbot is designed to simulate human-like conversations using predefined rules, intent recognition, and decision-making logic without relying on machine learning models or external AI APIs.

The project was created as part of an Artificial Intelligence Internship Program to demonstrate fundamental AI concepts such as control flow, intent mapping, conversational logic, and multilingual interaction.

---

## 📖 Project Overview

Most beginner chatbot projects only support a single language and respond with hardcoded outputs.

InternBot improves this concept by introducing language-aware responses:

- English input → English response
- Hinglish input → Hindi response
- Hindi (Devanagari) input → Hindi response

The chatbot uses rule-based decision making to identify user intent and generate appropriate responses.

---

## 🎯 Objectives

The main goals of this project are:

- Understand how rule-based AI systems work
- Learn control flow and decision-making logic
- Implement intent recognition
- Build a multilingual chatbot
- Practice Python programming fundamentals
- Develop a real-world AI internship project

---

## ✨ Features

### Current Features

- Continuous conversation loop
- Intent-based response system
- English language support
- Hinglish language support
- Hindi (Devanagari) language support
- Language-aware responses
- Exit command handling
- Unknown input handling
- Beginner-friendly architecture

---

## 🌐 Language Handling

InternBot follows a language-aware response strategy.

### English Input

Example:

User:
```
hello
```

Bot:
```
Hello! How can I help you?
```

---

### Hinglish Input

User:
```
kaise ho
```

Bot:
```
मैं ठीक हूँ। मैं आपकी कैसे सहायता कर सकता हूँ?
```

---

### Hindi Input

User:
```
नमस्ते
```

Bot:
```
नमस्ते! मैं आपकी कैसे सहायता कर सकता हूँ?
```

---

## 🧠 Supported Intents

The chatbot is designed around predefined intents.

### Greeting Intent

Examples:

- hello
- hi
- hey
- namaste
- नमस्ते

---

### Wellbeing Intent

Examples:

- how are you
- kaise ho
- aap kaise ho
- कैसे हो

---

### Introduction Intent

Examples:

- your name
- who are you
- tumhara naam kya hai
- तुम्हारा नाम क्या है

---

### Help Intent

Examples:

- help
- what can you do
- madad
- मदद

---

### Thanks Intent

Examples:

- thanks
- thank you
- shukriya
- धन्यवाद

---

### Project Information Intent

Examples:

- what is this project
- project details
- ye project kya hai
- यह प्रोजेक्ट क्या है

---

### Exit Intent

Examples:

- bye
- exit
- quit
- alvida
- अलविदा

---

## 🏗️ System Architecture

The chatbot follows a simple workflow:

```text
User Input
     │
     ▼
Input Cleaning
(lowercase + strip)
     │
     ▼
Language Detection
     │
     ▼
Intent Matching
     │
     ▼
Generate Response
     │
     ▼
Display Output
```

---

## ⚙️ Technologies Used

- Python 3
- Visual Studio Code
- Git
- GitHub

---

## 📂 Project Structure

```text
rule-based-ai-chatbot/
│
├── chatbot.py
├── README.md
├── screenshots/
└── .gitignore
```

---

## 🚀 How We Planned This Project

The chatbot is being developed using a step-by-step approach:

### Phase 1

Project Setup

- Create GitHub repository
- Configure development environment
- Plan chatbot architecture

### Phase 2

Intent Design

- Define chatbot intents
- Create multilingual input groups
- Design response structure

### Phase 3

Implementation

- Build conversation loop
- Implement language detection
- Add intent recognition logic
- Add fallback handling

### Phase 4

Testing

- Test English inputs
- Test Hinglish inputs
- Test Hindi inputs
- Test edge cases

### Phase 5

Documentation & Deployment

- Update README
- Upload screenshots
- Publish project on GitHub

---

## 🔮 Future Improvements

Potential future enhancements:

- Context-aware conversations
- Voice interaction
- GUI application
- Web version
- Advanced intent detection
- Additional language support

---

## 👨‍💻 Author

Kamal Solanki

Artificial Intelligence Internship Project 2026

Built with Python and Rule-Based AI Concepts.
