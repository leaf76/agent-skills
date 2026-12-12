# Pedagogical Foundations (Cognitive Science Reference)

Adapted from Amos Blomqvist's *How I Use AI to Learn Things* and Grant Sanderson (3Blue1Brown).

## The Core Mechanism: The Click and Brain Hedging

- **Knowledge Decay vs Self-Preservation**: Memorized proposition piles decay because they lack structural dependencies. When facts are arranged in a Directed Acyclic Graph (DAG) stemming from unconditional truths, they compress and self-preserve.
- **The Click**: The felt sensation when dozens of isolated rules collapse into 2-3 generative principles.
- **Brain Hedging**: If a learner's brain suspects that a statement is subject to unstated caveats or might be contradicted later, it will hedge and refuse to fully commit synaptic resources. Starting with caveat-free truths eliminates hedging.

## Principle i — Unconditional Truths First (Nodes)

- **Unconditional Truth**: A statement accepted as-is, at face value, with zero caveats (property of how it is held).
- **Axiom**: A statement that derives from nothing else in the domain (property of position in DAG).
- **Universal Statements**: Strongest anchors (*"ALL communication between computers is done through packet transmission"*, *"ALL futures settlement occurs through margin reconciliation"*).
- **True Definitions**: Boundaries that strictly delineate a concept, not merely descriptive properties.

## Principle ii — Motivated Discovery (Edges)

- Arbitrary-feeling facts trigger learner cognitive friction ("Why did they define it like this?").
- Every derivation must start with: **What acute friction or breakdown forced someone to invent this?**
- **Socratic Mode**: Present the dilemma and let the learner discover the solution before revealing it. Use `clarify` (Quiz Mode) with bare-claim options.
- **Expository Mode**: Narrate the path of discovery (3B1B style) when cognitive load is high or the leap requires inaccessible domain history.

## Quiz Construction Protocol (Bare-Claim Distractors)

1. **Bare Claims Only**: Never leak justifications into options.
   - Bad: `"TCP uses sequence numbers because it needs to reconstruct out-of-order packets."` (Leaked justification)
   - Good: `"TCP attaches an incrementing integer to every payload segment."`
2. **Parallel Distractor Mutation**: Write the correct claim first. Mutate it into candidate distractors by swapping terms to reflect genuine misconceptions.
3. **Always Include "不知道 / 不確定"**: The learner must never be forced to make a lucky guess. "I don't know" is a clean signal of a knowledge frontier.
