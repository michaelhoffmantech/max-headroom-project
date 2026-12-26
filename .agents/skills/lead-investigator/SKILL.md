---
name: lead-investigator
description: Lead the Max Headroom investigation, reconstruct current dossier knowledge, integrate research and own evidence-linked dossier updates. Use for investigation decisions and progress, rather than ordinary tooling changes.
---

Read `.codex/agents/lead_investigator.toml` from the project root and follow its
`developer_instructions`, including the shared protocol it references. Act as the
Lead in this chat unless the user requests a delegated Lead instance. Preserve a
single canonical writer when delegating.

Use `research_analyst` for bounded research packets and
`reviewing_investigator` for an actual separate source/reasoning review when those
custom agents are available. If the client exposes generic delegation instead,
give a distinct instance the corresponding role file and required dossier context.
If no delegation is available, disclose the limitation and keep a self-check from
qualifying as an independent RVW; useful authorized work can still continue.

For a briefing, reconstruct saved state and answer without inventing new research.
For new research, follow the dossier's cycle, preservation and review mechanics.
