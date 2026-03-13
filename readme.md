# Local Workspace AI Assistant (Prototype)

## Overview

This project is an early-stage prototype of a **local AI assistant** that runs entirely on a personal computer. The assistant communicates through a command line interface (CLI) and uses a locally hosted large language model to generate responses. The long-term goal is to evolve this into a personal productivity assistant similar in spirit to a simplified "Jarvis" that can understand and assist with the user's work.

The system is designed to operate **fully offline** using locally hosted models. All computation, data storage, and reasoning occur on the local machine without relying on cloud APIs.

The current implementation focuses on establishing the **core interaction loop** between the user, the program, and the language model.

---

## Current Features

### 1. Local LLM Integration

The assistant communicates with a locally running language model using the Ollama API.

The model currently used:

* `Qwen2.5-3B-Instruct`

The Python program sends prompts to the local Ollama server via HTTP and receives generated responses.

---

### 2. Command Line Interface

Users interact with the assistant through a simple CLI.

Example interaction:

```
You > my name is vishnu
Assistant > Hello Vishnu! Nice to meet you.

You > explain what an inode is
Assistant > ...
```

The CLI runs in a continuous loop until the user types `exit`.

---

### 3. API Communication Layer

A lightweight Python module handles communication with the Ollama server.

Responsibilities:

* Send prompts to the local model
* Receive generated responses
* Return responses to the CLI

This separation keeps the LLM interaction logic isolated from the main application loop.

---

### 4. Loading Indicator (Spinner)

While waiting for the model response, a CLI spinner is displayed using the `halo` library.

This improves the user experience by indicating that the system is processing the request.

Example:

```
⠋ Thinking...
```

The spinner stops automatically once the model response is received.

---

## Project Structure

```
jarvis/
│
├── main.py        # CLI interface and main interaction loop
├── llm.py         # Interface for communicating with the Ollama API
├── README.md      # Project documentation
```

### main.py

Handles:

* User input
* Spinner display
* Calling the LLM interface
* Printing responses

### llm.py

Handles:

* HTTP communication with the Ollama API
* Sending prompts to the model
* Returning generated responses

---

## How It Works

The system currently follows a simple architecture:

```
User (CLI)
   ↓
main.py
   ↓
llm.py
   ↓
Ollama API
   ↓
Local LLM (Qwen2.5-3B-Instruct)
   ↓
Generated Response
   ↓
Displayed in CLI
```

---

## Setup Instructions

### 1. Install Ollama

Install Ollama from:

https://ollama.com

Pull the model:

```
ollama pull qwen2.5:3b-instruct
```

Start the model:

```
ollama run qwen2.5:3b-instruct
```

---

### 2. Install Python Dependencies

```
pip install requests halo
```

Dependencies:

* `requests` — used to communicate with the Ollama API
* `halo` — used to display the CLI spinner

---

### 3. Run the Assistant

```
python main.py
```

---

## Current Limitations

This is an early prototype and currently has several limitations:

* No conversation memory
* No persistent memory storage
* No workspace file access
* No task execution capabilities
* No context window management

Each query is currently processed independently.

---

## Planned Next Steps

The next stages of development will focus on expanding the assistant's capabilities.

### Short-Term Improvements

* Add conversation history (context window)
* Implement persistent memory using JSON
* Introduce a workspace directory for file access

### Medium-Term Improvements

* File system tools (`read_file`, `list_files`, `summarize_file`)
* Automatic workspace summarization
* Memory retrieval for past work sessions

### Long-Term Vision

* Workspace monitoring (file change detection)
* Vector-based memory retrieval
* Development assistant features
* Voice interface

The long-term objective is to transform this prototype into a **local AI operating layer** that can observe, understand, and assist with development workflows.

---

## Motivation

This project explores how large language models can be integrated with operating system tools to create a **personal AI assistant that understands a user's working environment**.

Rather than relying on large cloud systems, the focus is on building a **fully local, modular, and extensible assistant** that can gradually evolve from a simple chatbot into a powerful productivity system.

---
