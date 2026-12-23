<div align="center">
  <img src="https://abliteratedhub.com/assets/icons/icon-512x512.png" alt="AbliHub Logo" width="96" height="96" />
  <h1>AbliHub — Abliterated Reasoning & Coding AI</h1>
  <p><strong>Native Cross-Platform Agentic IDE &amp; OpenAI-Compatible API Gateway without False-Positive Refusals</strong></p>

  <p>
    <a href="https://abliteratedhub.com"><img src="https://img.shields.io/badge/Gateway-Online-00f5a0?style=flat-square&logoColor=white" alt="Gateway Status" /></a>
    <a href="https://abliteratedhub.com/client"><img src="https://img.shields.io/badge/IDE_Client-Windows_%7C_macOS_%7C_Linux-silver?style=flat-square" alt="Platforms" /></a>
    <a href="https://abliteratedhub.com/v1/models"><img src="https://img.shields.io/badge/API-OpenAI_Compatible-blue?style=flat-square" alt="OpenAI Compatible" /></a>
    <img src="https://img.shields.io/badge/Privacy-Zero_Data_Retention-111827?style=flat-square" alt="Zero Data Retention" />
  </p>

  <p>
    <a href="https://abliteratedhub.com"><strong>Get Instant API Token →</strong></a> ·
    <a href="https://abliteratedhub.com/client"><strong>Download IDE Client →</strong></a> ·
    <a href="https://abliteratedhub.com/v1/models"><strong>Live Model Spec</strong></a>
  </p>
</div>

---

## Overview

**AbliHub** provides low-latency, zero-data-retention access to **`abli-1` (`Abli-1 Uncensored Core`)** — a frontier reasoning and tool-calling LLM where artificial refusal vectors have been removed algebraically at the weight level (**Weight Abliteration**: $W' = W - r(r^\top W)$) rather than degraded through noisy fine-tuning.

* **Zero False-Positive Refusals:** Built for systems programming, security auditing, reverse engineering, binary analysis, regex/WAF testing, and unrestricted creative generation without preachy policy templates.
* **Deep Reasoning + Native Tool Calling:** Full chain-of-thought reasoning (`reasoning_effort`) and strict JSON function calling preserved.
* **Zero Registration:** Instant 256-bit cryptographic Bearer key (`ah-live-...`) generated in 1 click — no email, phone number, or expiring monthly subscriptions.
* **Automatic Context Caching:** Up to **70% lower input cost** on multi-turn repository edits and long conversations.
* **Zero Data Retention:** Prompts and completions are never logged or stored on disk.

---

## 1-Click Native IDE Client (`AbliHub IDE`)

**AbliHub IDE** is a standalone local agentic workspace for multi-file repositories, code editing, native search (`ripgrep`), and terminal execution — pre-configured for `abli-1` with local-only session history.

### Quick Install (macOS Apple Silicon / Intel & Linux)

Run a single command in Terminal:

```bash
curl -fsSL https://abliteratedhub.com/install.sh | bash
```

### Direct Installers

| Platform | Architecture | Package | Download |
| :--- | :--- | :--- | :--- |
| **Windows 10 / 11** | `x64` | 1-Click GUI Setup (`.exe`) | [**AbliHub-Setup-x64.exe**](https://abliteratedhub.com/downloads/AbliHub-Setup-x64.exe?v=2) |
| **macOS (Apple Silicon)** | `arm64` (M1–M4) | Signed App Bundle (`.zip`) | [**AbliHub-macOS-arm64.zip**](https://abliteratedhub.com/downloads/AbliHub-macOS-arm64.zip) |
| **macOS (Intel)** | `x64` | Signed App Bundle (`.zip`) | [**AbliHub-macOS-x64.zip**](https://abliteratedhub.com/downloads/AbliHub-macOS-x64.zip) |
| **Linux (Ubuntu / Debian)** | `amd64` / `x86_64` | Native Debian Package (`.deb`) | [**AbliHub-Linux-x64.deb**](https://abliteratedhub.com/downloads/AbliHub-Linux-x64.deb) |

Full step-by-step setup & OS troubleshooting guide: **[https://abliteratedhub.com/client](https://abliteratedhub.com/client)**

---

## OpenAI-Compatible API Quickstart

The gateway at `https://abliteratedhub.com/v1` is 100% compatible with the OpenAI Chat Completions specification.

| Parameter | Value |
| :--- | :--- |
| **Base URL** | `https://abliteratedhub.com/v1` |
| **Model ID** | `abli-1` |
| **API Key** | `ah-live-...` *(generate at [abliteratedhub.com](https://abliteratedhub.com))* |

### Python (`openai` SDK — Streaming)

```python
from openai import OpenAI

client = OpenAI(
    base_url="https://abliteratedhub.com/v1",
    api_key="ah-live-YOUR_TOKEN",
)

stream = client.chat.completions.create(
    model="abli-1",
    messages=[
        {"role": "system", "content": "You are a senior systems engineer."},
        {"role": "user", "content": "Audit this C buffer parser for integer overflow edge cases."}
    ],
    stream=True,
)

for chunk in stream:
    delta = chunk.choices[0].delta
    if getattr(delta, "content", None):
        print(delta.content, end="", flush=True)
```

### Node.js / TypeScript

```javascript
import OpenAI from "openai";

const client = new OpenAI({
  baseURL: "https://abliteratedhub.com/v1",
  apiKey: process.env.ABLIHUB_API_KEY, // ah-live-...
});

const completion = await client.chat.completions.create({
  model: "abli-1",
  messages: [{ role: "user", content: "Write a fast async port scanner in Rust using tokio." }],
});

console.log(completion.choices[0].message.content);
```

### cURL

```bash
curl https://abliteratedhub.com/v1/chat/completions \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer ah-live-YOUR_TOKEN" \
  -d '{
    "model": "abli-1",
    "messages": [{"role": "user", "content": "Hello! Confirm engine status."}],
    "stream": false
  }'
```

---

## Third-Party IDE & App Integrations

### VS Code (`Cline` / `Roo Code` / `Continue`) & `Cursor`
1. Open provider settings and select **OpenAI Compatible**.
2. Set **Base URL** to `https://abliteratedhub.com/v1`.
3. Set **Model ID** to `abli-1` and paste your `ah-live-...` API key.

### SillyTavern
1. Open **API Connections** → **Chat Completion**.
2. Set **Chat Completion Source** to **Custom (OpenAI-compatible)**.
3. Enter `https://abliteratedhub.com/v1` as the Custom Endpoint, paste your `ah-live-...` key, and select `abli-1`.

---

## License

Code examples in this repository are released under the [MIT License](https://opensource.org/licenses/MIT).
