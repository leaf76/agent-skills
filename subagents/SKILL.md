---
name: subagents
description: Orchestrates specialized cognitive sub-agents for deep research, red-teaming, RCA, and QA.
---

# Sub-Agents Orchestration Skill

Use this skill when decomposing complex tasks into specialized cognitive sub-agents.

## Core Cognitive Archetypes

| Archetype | Prompt Reference | Primary Focus | Output Contract |
|---|---|---|---|
| **🔍 Deep Research** | [`references/deep-research.prompt.md`](references/deep-research.prompt.md) | Multi-file survey, API lookup, call-graph mapping | Structured Fact Sheet & Dependency Map (Read-Only) |
| **😈 Devil's Case** | [`references/devil-case.prompt.md`](references/devil-case.prompt.md) | Red-teaming, edge cases, failure modes, security | Risk Matrix & Stress-Test Scenarios |
| **🎯 5-Whys RCA** | [`references/5whys-rca.prompt.md`](references/5whys-rca.prompt.md) | Deep root-cause investigation (≥5 levels deep) | 5-Whys Causal Chain Diagram & Structural Fix |
| **🧪 Blind QA** | [`references/blind-qa.prompt.md`](references/blind-qa.prompt.md) | Black-box / contract testing without confirmation bias | Failing/Passing Test Suites & Verification Proof |
| **⚖️ Plan Critic** | [`references/plan-critic.prompt.md`](references/plan-critic.prompt.md) | Architecture trade-offs, alternative evaluation | Multi-Option Decision Matrix & Trade-offs |

## Proactive Delegation Rules

1. **Wide Survey (Files ≥ 3)** → Automatically spawn **Deep Research**.
2. **Plan Mode / Architectural Proposals** → Concurrently spawn **Devil's Case** + **Plan Critic**.
3. **Bug / Regression Investigation** → Automatically spawn **5-Whys RCA**.
4. **Pre-Ship Validation** → Automatically spawn **Blind QA**.

## Spawning Protocol

- **Goal & Non-Goals**: Explicitly specify what the sub-agent must and must not do.
- **Scope Limit**: Define allowed directory/file paths.
- **Synthesis**: Main agent spot-checks child output, runs end-to-end verification, and retains accountability.
