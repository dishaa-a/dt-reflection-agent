### Daily Reflection Tree – Deterministic Agent

## Overview

This project implements a deterministic end-of-day reflection tool that guides employees through a structured conversation across three psychological axes:

Locus of Control (Victim vs Victor)
Orientation (Entitlement vs Contribution)
Radius of Concern (Self vs Others)

The system uses a decision tree — not an LLM — ensuring predictability, auditability, and consistency.

## Structure
tree/          → Reflection tree data + diagram
agent/         → CLI agent implementation
transcripts/   → Sample conversation paths
write-up.md    → Design rationale

## How to Run
cd agent
python main.py

## Key Features
Deterministic branching (no randomness)
Fixed-option questions
Signal-based state tracking
Axis-based reflection summaries
Fully data-driven tree (loaded from TSV)

## Design Philosophy
Reflection, not evaluation
Awareness over judgment
Structured thinking over AI generation
## Bonus Features

CLI-based interactive agent
Multiple conversation paths demonstrated
Clean, extensible tree structure