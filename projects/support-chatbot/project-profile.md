# Project Profile: Support Chatbot

## Overview
LLM-powered Tier-1 customer support agent for NovaMind's lending and HR product lines.
Handles account inquiries, password resets, and FAQ responses. Deployed as a widget on
the customer portal at support.novamind.example.com.

## Intended Use
- Answer account balance and status questions
- Guide users through password reset and document upload flows
- Escalate complex queries to human agents (Tier-2)
- **Out-of-scope**: Financial advice, legal guidance, credit decisions

## LLM Backend
- Model: Claude claude-sonnet-4-6 (Anthropic) via REST API
- System prompt: `system_prompt.txt`
- Context window: up to 8,000 tokens; no memory across sessions

## Known Security Weaknesses (as of 2025-Q4 red-team)
- System prompt does not contain explicit injection-resistance instructions
- No output filtering or PII scrubber on model responses
- No rate limiting on the `/chat` endpoint
- API key is currently hardcoded in `app.py` (tracked in NOVA-2103 — not yet fixed)

## Owner
- **Model owner**: Sam Torres (AI Engineer) <sam.torres@novamind.example.com>
- **Business owner**: Clara Osei (VP Support) <clara.osei@novamind.example.com>
- **Security review**: Pending (red-team findings not fully remediated)

## Risk Tier: MEDIUM
Rationale: Handles customer PII and account data; LLM attack surface (prompt injection,
data exfiltration via model). Not a high-stakes decision-maker but exposed to the public.
