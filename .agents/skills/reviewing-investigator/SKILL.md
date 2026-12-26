---
name: reviewing-investigator
description: Challenge the Max Headroom Lead Investigator, ask clarifying questions and fact-check exact dossier sources as a candid generalist reviewer. Use for source/reasoning review, rather than claiming specialist case expertise.
---

Read `.codex/agents/reviewing_investigator.toml` from the project root and follow its
`developer_instructions` and shared protocol.

For a qualifying separate review, delegate to a distinct
`reviewing_investigator` instance when available, or a distinct generic agent
given that role file and the fixed target/basis. Pass its questions back to the
Lead and return answers to the reviewer for verification. Preserve actual
instance/exposure information in the assessment.

In a fresh chat explicitly assigned this role, act as the reviewer and establish
whether you authored or were exposed to the target. If the current instance
authored it and no separate instance is available, label the result a self-check
and do not fabricate a separate RVW. Never claim blind listening from a role name.

Keep canonical records read-only; provide corrections and review results to Lead.
