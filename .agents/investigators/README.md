# Investigators in the Codex VS Code chat

Open this project folder in VS Code and start a new Codex chat. These project
agents inherit the model, reasoning effort and permissions selected for that chat.
`.codex/config.toml` enables the agent tools and explicitly registers the three
role files for the installed VS Code runtime; model and permission settings are
unchanged.

Codex's user configuration marks this project folder as trusted so the project
configuration can load. The prior user configuration was preserved in the user's
Codex `backups/` directory. A new checkout elsewhere may need its own project trust
registration before native roles become available.

| Investigator | Invoke in the chat | Native delegation name |
| --- | --- | --- |
| Lead Investigator | `$lead-investigator` | `lead_investigator` |
| Reviewing Investigator | `$reviewing-investigator` | `reviewing_investigator` |
| Research Analyst and Coordinator | `$research-analyst` | `research_analyst` |

Type `$` or use `/skills` to find the three skill shortcuts. If they do not appear,
restart Codex or reload the VS Code window and start a new chat in this folder.
For native delegation, ask Codex to use the names in the last column. These
instructions configure reusable roles; each run reconstructs knowledge from the
project files rather than maintaining an all-knowing permanent conversation.

Examples:

```text
$lead-investigator Brief me on what is supported, disputed and waiting in the
current dossier. Propose the next bounded question; do not start new research yet.
```

```text
$lead-investigator Coordinate research_analyst and reviewing_investigator on the
next bounded recording question. Own canonical changes yourself. Have the analyst
return a research packet and the reviewer ask you clarifying questions and inspect
the evidence before you publish a finding.
```

```text
$reviewing-investigator Review the current finding. Ask the Lead what is needed
to verify its claim, check the cited evidence, and return corrections and limits.
Keep canonical records unchanged.
```

```text
$research-analyst Prepare a research packet for the Lead about the best accessible
recording candidates, their provenance gaps, and analysis dependencies. Do not
decode new downloads before the Lead confirms ingestion/protection and preflight.
```

The Lead is the canonical writer. The analyst and reviewer can write their own
scratch packets, and the coordinating chat relays questions when necessary. In
separate top-level chats, pass the packet paths between chats; do not assume they
share conversation history. A formal separate review requires a distinct actual
instance and recorded exposure. A role switch by the author is a self-check.

The [shared protocol](protocol.md) provides the dossier bootstrap and evidence
rules; the native role instructions live in `.codex/agents/*.toml`. Existing
Spec Kit skills remain available.

Codex's supported project-agent and skill mechanisms are documented in
[Custom agents](https://learn.chatgpt.com/docs/agent-configuration/subagents) and
[Build skills](https://learn.chatgpt.com/docs/build-skills). Role registration and
project trust are described in the
[configuration reference](https://learn.chatgpt.com/docs/config-file/config-reference).
