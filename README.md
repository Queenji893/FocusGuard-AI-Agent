# FocusGuard: Multi-Agent Attention Intervention System

FocusGuard is a personal concierge agent network built to help students stay away from short-form video addictions (like Instagram Reels and YouTube Shorts). It uses a local multi-agent structure to track distractions, calculate real-time competitive losses, and maintain a strict study environment.

## 📚 Course Concepts Implemented (5-Day Google Agent Course)

This project applies the specific engineering guidelines learned throughout the intensive framework:

### 1. Multi-Agent Interoperability (Day 1 & 2 ADK principles)
Instead of a generic single script, the architecture splits responsibilities across distinct functional blocks:
- **Sentinel Agent:** Runs quietly to parse active window titles and application metadata.
- **Stoic Mentor Agent:** Processes tracking logs and coordinates the appropriate intervention response.
- **Environment Governor Agent:** Simulates the system-level workflow to close down distractions and bring focus files to the front.

### 2. Custom Agent Skills (Day 3 Codelabs)
Features a deterministic mathematical skill function (`calculate_rank_loss`). When a distraction trigger occurs, it updates the session state to calculate exactly how many thousands of competitors are passing the user based on elapsed time parameters.

### 3. Long-Term State Persistence & Memory (Day 3 Database)
Utilizes a local client-side SQLite3 storage core (`focus_guard_memory.db`). It automatically queries and tallies old session times into a dynamic Grand Total, ensuring the student cannot reset the mentor's strict evaluation loop by restarting the terminal.

### 4. Client-Side Security Guardrails (Day 4 Safety Scans)
Protects personal privacy via a pre-agent processing loop (`clean_private_data`). If a user opens windows displaying sensitive terms like passwords, OTPs, or private chat tags, the system flags the string locally and replaces it with static mask indicators before payloads touch the AI node.

### 5. Spec-Driven Design & Observability (Day 5 Production logs)
Fully managed through a formal master configuration schema (`SYSTEM_SPEC`). The engine exports highly structured JSON trace files detailing exact metrics, tracking intervals, and automated events for error debugging and runtime testing.

## 💻 Technical Execution and Verification Logs

To review the automated multi-agent telemetry stream locally on your terminal session, run the core pipeline:

```bash
python focusguard_cli.py
```

The system will verify the security guardrails, load the local memory state, and output a structured operational log profile cleanly on the runtime console interface.
