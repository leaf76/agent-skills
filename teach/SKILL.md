---
name: teach
description: Teach any concept with a 3-phase interactive mastery loop.
version: 0.1.0
author: Hermes
license: MIT
metadata:
  hermes:
    tags: [Pedagogy, Teaching, Socratic, Interactive, Obsidian]
    related_skills: [ai-memory]
---

# Teach (Interactive Mastery Learning)

Structures conceptual teaching into a dependency graph of unconditional truths and motivated discoveries.
Prevents knowledge rot by replacing memorized propositions with verifiable understanding, mirrored live into Obsidian.
Uses Python standard library scripts and native Hermes tools without external framework dependencies.

## When to Use
- User asks to learn, study, understand, or explore any concept ("幫我學...", "教我...", "我想搞懂...", "這原理是什麼").
- Explaining complex architectures, trading mechanics, algorithms, or distributed systems.
- User mentions Socratic learning, mastery learning, or the 3-phase probe/plan/teach loop.
- User wants structured learning notes mirrored into Obsidian with callouts.

## Prerequisites
- Obsidian notes directory: `/Users/cy76/AI-Memory/Knowledge/learning/` (created automatically by the script).
- Hermes interactive tools: `clarify` (for Quiz Mode and Goal Mode), `delegate_task` (for fact verification).
- Python 3.10+ standard library for running `scripts/md_log.py`.

## How to Run
The canonical workflow coordinates Hermes tools across three strict phases:
1. **Probe**: Invoke `clarify` in Quiz Mode (bare claims + "不知道") to bracket knowledge floor and ceiling, then pin down learning scope in Goal Mode.
2. **Plan**: Spawn a subagent via `delegate_task` to verify first principles, draft a Mermaid dependency DAG, present it, and stop for user approval.
3. **Teach**: Walk the DAG node-by-node (Motivate -> Establish -> Connect -> Quiz-Check), logging every exchange to Obsidian via `scripts/md_log.py` invoked through `terminal`.

## Quick Reference
- Initialize Obsidian note: `python scripts/md_log.py init --topic "<Topic>"`
- Log user response: `python scripts/md_log.py user --topic "<Topic>" --text "<Text>"`
- Log teacher lesson: `python scripts/md_log.py assistant --topic "<Topic>" --text "<Lesson>"`
- Log interactive quiz: `python scripts/md_log.py quiz --topic "<Topic>" --question "<Q>" --options '<JSON>'`
- Log quiz grading: `python scripts/md_log.py quiz-answer --topic "<Topic>" --status <correct|incorrect|dont_know> --selected "<Sel>" --correct "<Corr>" --explanation "<Exp>"`
- Load pedagogy theory: call `skill_view` with `file_path="references/pedagogy.md"`

## Procedure

### Step 1: Initialize Topic in Obsidian
Invoke through the `terminal` tool:
```bash
python3 /Users/cy76/.hermes/skills/education/teach/scripts/md_log.py init --topic "<Topic Title>"
```

### Step 2: Phase 1 — Probe
1. **1a. Current Level (Quiz Mode)**:
   - Call `clarify` with single-choice questions.
   - Construct bare-claim options with zero justification in option labels.
   - Always append `"不知道 / 不確定"` as the final option.
   - Binary-search difficulty: jump sharply on correct answers; probe around incorrect answers.
   - Provide immediate grading feedback (`✓ Correct!`, `✗ Incorrect.`, or `· You said: 不知道`) with explanation.
2. **1b. Goal Definition (Goal Mode)**:
   - Call `clarify` to define the learner's concrete target outcomes and desired depth.

### Step 3: Phase 2 — Plan (Checkpoint Gate)
1. Verify domain first principles and definitions using `delegate_task` to prevent LLM hallucinations.
2. Draft the lesson plan:
   - Narrative approach in prose.
   - Mermaid dependency DAG (Unconditional truths at roots, motivated nodes in middle, goal at sink).
3. Present the plan and DAG to the learner, then **stop and wait for user approval** before proceeding.

### Step 4: Phase 3 — Teach (Node-by-Node Loop)
For each node in the dependency DAG:
1. **Motivate**: Explain why this node is needed now and what limitation it resolves.
2. **Establish**: State unconditional truths plainly, or guide discovery (Socratic via `clarify` or Expository).
3. **Connect**: Explicitly trace the edge connecting this node to prior foundations.
4. **Quiz-Check**: Verify comprehension with a graded `clarify` quiz before progressing to dependent nodes.
5. Mirror each exchange to Obsidian with `scripts/md_log.py` invoked through `terminal`.

## Pitfalls
- **Giveaway Quiz Options**: Leaking the "why" into the correct option makes it longer and recognizable. Keep all options bare claims.
- **Punishing "I don't know"**: Treating "不知道" as an error destroys honest frontier mapping. Treat it as a clean boundary signal.
- **Skipping Plan Approval**: Advancing to Phase 3 without explicit learner sign-off risks building on flawed assumptions.
- **Decreed Facts**: Asserting formulas or rules without motivating the breakdown that forced their invention.
- **Unverified Visuals**: Emitting complex diagrams without verifying readability and arrow directions via `vision_analyze`.

## Verification
Execute the test script to verify environment and logging readiness:
```bash
python3 /Users/cy76/.hermes/skills/education/teach/scripts/md_log.py init --topic "Teach_Verification" && rm "/Users/cy76/AI-Memory/Knowledge/learning/Teach_Verification.md"
```
When this returns `INITIALIZED: ...` and exits cleanly, the skill is verified.
