# BrewLine — Voice Ordering Agent (DataForge x Pathway x Rime Hackathon)

A hands-busy voice ordering assistant that proves it handles **interruption
and recovery**: when a customer changes their order mid-confirmation, the
agent stops the stale audio, discards the outdated tool result, and speaks
back only the corrected total.

## Target user & why voice is necessary
A customer ordering coffee while driving or with hands full. Typing an order
isn't an option — voice is the only usable channel. Removing speech removes
the product.

## The hard voice problem we chose
**Interruption and recovery.** Order pricing/availability is checked via a
simulated slow backend call. If the customer speaks again before that check
returns, the agent must not read out the now-stale total.

## Architecture
```
User mic ─▶ LiveKit room ─▶ Deepgram STT ─▶ GPT-4o-mini (LLM + tool calling)
                                                   │
                                     check_order_total (function tool,
                                     simulated 3s pricing lookup, version-
                                     checked for staleness)
                                                   │
                                                   ▼
                                          Rime TTS (arcana, websocket
                                          streaming) ─▶ LiveKit room ─▶ user
```
- **Orchestration/transport:** LiveKit Agents (`AgentServer` / `AgentSession`)
- **VAD / turn detection:** Silero (bundled)
- **STT:** Deepgram nova-3
- **LLM:** OpenAI gpt-4o-mini
- **TTS (primary spoken output):** Rime — model `arcana`, speaker
  `<FILL IN FROM RIME'S LIVE CATALOG BEFORE SUBMITTING>`, language `eng`,
  `use_websocket=True` for lower-latency streaming
- **Endpoint/transport:** Rime's default HTTP/WebSocket API via the official
  `livekit-plugins-rime` package (not LiveKit Inference) — swap this note if
  your team switches
- **Audio format:** PCM (plugin default)

## Setup
```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # fill in real keys — never commit .env
python agent.py dev
```
Connect via the LiveKit Agents Playground (or your own frontend) pointed at
your LiveKit Cloud project.

## Known limitations
- Menu and pricing are hardcoded (`MENU` dict in `agent.py`) — not a real POS.
- Staleness detection is a manual version counter, not a production-grade
  cancellation primitive — documented deliberately in RIME_EVIDENCE.md so
  judges can see exactly how it works.
- No telephony bridge — this is browser/WebRTC only in the current build.
- Single order at a time; no persistence across sessions.

## Failure behavior
- Unknown menu items → agent asks for clarification instead of guessing a
  price.
- If Rime TTS is unreachable, `<DESCRIBE YOUR FALLBACK HERE — REQUIRED BY THE
  HACKATHON RULES. Even "the agent goes silent and logs an error" is a valid,
  disclosed answer, but you must state something.>`

## Speech provider
Rime is the default and only TTS path in this build (no fallback provider
configured yet — see "Failure behavior" above; disclose whatever you decide
before the demo).

See `RIME_EVIDENCE.md` for the acceptance test, procedure, and results.
