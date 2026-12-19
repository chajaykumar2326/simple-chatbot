# Simple Chatbot

A command-line AI chatbot with conversation memory, built with Python and Ollama. It runs fully offline and is free to use.

## Features
- Remembers earlier messages in the conversation
- Runs locally with the llama3.2 model, no API key needed

## How to run
1. Install Python and Ollama
2. Run `ollama pull llama3.2`
3. Run `pip install ollama`
4. Run `python chatbot.py`
5. Type `quit` to exit

## How it works
The program stores every message in a list called `history` and sends the whole list to the model each time, which is how the bot remembers the conversation.
