# ScamShield AI

An AI-powered scam detection and alert automation system built using **Kestra Workflows**, **FastAPI**, **OpenRouter LLMs**, and **Twilio WhatsApp Automation**.

ScamShield AI analyzes suspicious messages in real time, detects phishing/social-engineering patterns using AI, and automatically sends WhatsApp alerts through an orchestrated Kestra workflow.

---

# Features

- ⚡ AI-powered scam detection
- 🔄 Workflow orchestration with Kestra
- 📲 Real-time WhatsApp alerts
- 🧠 OpenRouter LLM integration
- 🚨 Risk score + scam explanation
- 🐳 Dockerized Kestra setup
- 🔗 Webhook-based workflow execution

---

# Architecture

```text
User Message
      ↓
Kestra Workflow
      ↓
FastAPI Backend
      ↓
OpenRouter AI Analysis
      ↓
WhatsApp Alert Automation