# Simple Chatbot

A command-line AI chatbot with conversation memory, built with Python and Ollama. It runs fully offline and is free to use.

## Features
- Remembers earlier messages in the conversation
- Runs locally with the llama3.2 model, no API key needed
- Web chat interface with a Clear chat button (Streamlit)
  
## How to run
1. Install Python and Ollama
2. Run `ollama pull llama3.2`
3. Run `pip install ollama streamlit`
4. Web version: run `streamlit run app.py`
5. Terminal version: run `python chatbot.py`

## Screenshot
![Chatbot screenshot](<<img width="2149" height="608" alt="screenshot png" src="https://github.com/user-attachments/assets/22d970d2-0334-443c-9c13-57e0fb5b0ecf" />
)
## How it works
The program stores every message in a list called `history` and sends the whole list to the model each time, which is how the bot remembers the conversation.
