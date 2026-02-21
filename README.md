# Curely AI Agent 🧠📞💊

Curely AI Agent is an intelligent healthcare assistant built using an AI agent architecture that provides conversational medical guidance and real-time support through an interactive interface. The system is designed to simulate a smart virtual medical companion capable of understanding user queries, generating contextual responses, and initiating automated actions based on critical situations.

One of the key highlights of Curely AI Agent is its **keyword-triggered calling feature using the Twilio API**, which enables the system to automatically initiate phone calls when specific emergency or predefined keywords are detected. This makes the assistant proactive and capable of responding beyond simple text interaction.

---

## 🚀 Key Features

- 🤖 AI-powered conversational healthcare assistant
- 🧠 Context-aware intelligent response generation
- 📞 Keyword-triggered automatic calling using Twilio API
- ⚡ Real-time interaction and response handling
- 🛠 Modular AI agent architecture with tool integration
- 💬 Interactive frontend interface
- 🔧 Configurable and extensible agent system
- 🧩 Tool-based execution framework

---

## 📞 Keyword-Triggered Calling (Twilio Integration)

Curely AI Agent integrates with the **Twilio API** to enable automated phone calls when certain critical keywords are detected.

### How it works:

- The AI agent continuously processes user input
- When predefined emergency keywords are identified
- The system triggers the Twilio API
- A phone call is automatically initiated to the configured number

This feature demonstrates real-world AI agent action capability beyond passive conversation.

Example use cases:

- Emergency alerts
- Caregiver notifications
- Medical assistance triggers

---

## 🏗 Architecture Overview

The project follows a modular and scalable AI agent design:

**Core Components:**

- `main.py`  
  Entry point that initializes and runs the AI agent

- `ai_agent.py`  
  Contains core AI agent logic and decision-making

- `tools.py`  
  Defines agent tools, including Twilio calling functionality

- `frontend.py`  
  Handles user interaction and interface

- `config.py`  
  Stores API keys, Twilio credentials, and configuration settings

---

## 🛠 Tech Stack

**Programming Language:**

- Python

**AI & Agent Framework:**

- LLM-based AI agent architecture
- Tool-calling agent design

**Communication Integration:**

- Twilio API (Keyword-triggered automated calling)

**Frontend:**

- Python-based UI interface

**Other Technologies:**

- REST API integration
- Modular architecture design

---

## ⚙ Installation Guide

### 1. Clone the repository

```bash
git clone https://github.com/hiya-123-byte/Curely-AI-Agent-2.git
cd Curely-AI-Agent-2
