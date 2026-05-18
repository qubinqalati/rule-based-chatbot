# 🤖 Rule-Based AI Chatbot
 
> A simple, beginner-friendly chatbot built with if-else logic and control flow — your first step into the world of AI.

![chatbot](/images/1.png)
 
---
 
## 📌 Project Overview
 
This project is a **rule-based chatbot** that runs entirely in the terminal. It responds to predefined user inputs using conditional logic — no machine learning, no APIs, just clean decision-making code. It's the perfect foundation for understanding how conversational AI works under the hood.
 
---
 
## 🎯 Goals
 
- Build a chatbot that can hold a basic conversation
- Handle common inputs like greetings, questions, and farewells
- Run in a continuous loop until the user chooses to exit
- Demonstrate core programming concepts: control flow and decision-making logic

![goal](/images/2.png)

---
 
## ✨ Features
 
| Feature | Description |
|---|---|
| 👋 Greetings | Responds to "hello", "hi", "hey", and similar inputs |
| 🚪 Exit Commands | Recognises "bye", "quit", "exit" to end the session |
| ❓ Basic Q&A | Handles a set of predefined questions and answers |
| 🔁 Continuous Loop | Keeps the conversation going until the user exits |
| 🛡️ Fallback Response | Returns a friendly default reply for unrecognised input |
 
---
 
## 🗂️ Project Structure
 
```
rule-based-chatbot/
│
├── main.py             # Main chatbot logic
├── README.md           # Project documentation
```
 
---
 
## 🚀 Getting Started
 
### Prerequisites
 
- Python 3.x installed on your machine
### Installation
 
```bash
# Clone the repository
git clone https://github.com/qubinqalati/rule-based-chatbot.git
 
# Navigate into the project folder
cd rule-based-chatbot
```
 
### Running the Chatbot
 
```bash
python main.py
```
 
---
 
## 💬 Example Interaction
 
```
You: hello
Bot: Hey there! How can I help you today?
 
You: what is your name?
Bot: I'm ChatBot, your rule-based assistant!
 
You: what can you do?
Bot: I can answer simple questions and have a basic conversation with you.
 
You: bye
Bot: Goodbye! Have a great day! 👋
```
 
---
 
## 🧠 How It Works
 
The chatbot uses a straightforward **if-else decision tree** to match user input to a response:
 
```python
user_input = input("You: ").lower().strip()
 
if user_input in ["hello", "hi", "hey"]:
    print("Bot: Hey there! How can I help you today?")
 
elif user_input in ["bye", "exit", "quit"]:
    print("Bot: Goodbye! Have a great day!")
    break
 
else:
    print("Bot: I'm not sure how to respond to that. Try asking something else!")
```
 
The loop runs continuously, processing each input until an exit command is received.
 
---
 
## 🔑 Key Concepts Demonstrated
 
- **Control Flow** — Using loops and conditionals to guide program execution
- **Decision-Making Logic** — Mapping inputs to outputs with if-elif-else chains
- **String Handling** — Normalising user input with `.lower()` and `.strip()`
- **Basic AI Concepts** — Understanding rule-based systems as a precursor to ML-based chatbots
---
 
## 🔮 Future Improvements
 
- [ ] Add more response categories (jokes, weather queries, small talk)
- [ ] Load responses from a JSON or CSV file for easier editing
- [ ] Add a simple web-based UI using Flask or Streamlit
- [ ] Implement basic NLP with keyword extraction
- [ ] Upgrade to a machine-learning model (the next step after rule-based!)
---
 
## 📚 What I Learned
 
This project introduced me to the fundamentals of conversational AI. By building a rule-based system first, I gained a solid understanding of how chatbots work before moving on to more advanced techniques like natural language processing and neural networks.
 
---
 
## 📄 License
 
This project is open source and available under the [MIT License](LICENSE).
 
---
 
*Built as a beginner AI project — one rule at a time. 🤖*