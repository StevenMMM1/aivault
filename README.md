# aivault

**AIVault** is a CLI-based intelligent personal knowledge base that stores notes locally and allows querying via OpenAI GPT-4. It simulates a private, chat-enabled memory vault.

## Features

- Add and read notes with CLI
- Ask GPT-4 questions based on stored notes
- Persistent local JSON storage
- Simple and intuitive Typer interface

## Installation

```bash
pip install -r requirements.txt
```

## Usage

Set your OpenAI key:

```bash
export OPENAI_API_KEY=your_key_here
```

Add a note:

```bash
python main.py add "Docker Tips" "Use multi-stage builds for smaller images."
```

List notes:

```bash
python main.py list
```

Ask something:

```bash
python main.py ask "Docker Tips" "How do I optimize image size?"
```
