Title: Dev-Agent Context Engineering Principles
Status: ACTIVE
Mode: GOVERNANCE_FIRST_BOOTSTRAP
Deployability: NOT_DEPLOYABLE_TO_PRODUCT_RUNTIME
Owner: dev-agent-stewards
Purpose: Establishes principles for engineering context — borrowed from davidkimai context engineering
Applies to: All dev-agent context loading decisions
Out of scope: Product runtime context
Authoritative inputs: []
Enforced by: []
Change requires: dev-agent-stewards approval

# Dev-Agent Context Engineering Principles

## Borrowed Concepts

This document captures concepts borrowed from https://github.com/davidkimai/Context-Engineering

## Core Principles

### 1. Context Is Broader Than Prompt

Context encompasses:
- Prompt content
- Retrieved files and their contents
- Active tool definitions
- Session state
- Memory from prior sessions
- User preferences and feedback
- Governance rules in scope

A prompt without supporting context is incomplete.

### 2. Token Budget Discipline

Tokens are a finite resource. Every token must earn its place:
- Include what is directly relevant
- Exclude what is inferrable
- Prune verbose content before dropping relevant content
- Never pad context with irrelevant examples

### 3. Pruning Beats Padding

When context budget is tight:
- Remove verbose examples
- Remove comments from code
- Remove unrelated files
- Summarize old chat history
- Never: add irrelevant content to fill space

### 4. Context Is Memory + Retrieval + Tool + State + Control Flow

Effective context engineering considers:
- **Memory**: What was established earlier in this session?
- **Retrieval**: What files are most relevant to this task?
- **Tool**: What tools are available and their constraints?
- **State**: What is the current state of the codebase?
- **Control Flow**: What decisions have been made that constrain next steps?

### 5. Source Attribution Is Mandatory

Every factual claim about code must cite:
- File path
- Relevant lines
- The specific fact being attributed

No attribution = no fact assumed.

### 6. Progressive Disclosure

Start with essential context only:
- Add detail progressively as needed
- Don't overwhelm with full files when summary suffices
- When exact details needed, load specific sections

## Context Loading Best Practices

1. Lead with the task description and constraints
2. Load governance context relevant to the domain
3. Load source files directly related to the task
4. Use line-number references for specific code
5. Prune before you hit the limit — don't wait until over

## Anti-Patterns

- **Verbose loading**: Including full files when relevant section would suffice
- **Padding**: Adding example files not related to the task
- **Assumption stacking**: Building on inferred facts without attribution
- **Static loading**: Loading all context upfront instead of progressively

---

Binding Status
This file is binding only when enforced by:
- governance/dev-agent/schemas/*
- scripts/dev-agent/runtime/*
- scripts/dev-agent/audit/*
- scripts/verification/dev-agent/*
- tests/dev-agent/security/*
- tests/dev-agent/replay/*
- tests/dev-agent/integration/*
- .github/workflows/dev-agent-policy-check.yml

This file does not authorize product runtime AI behavior or deployable customer-facing execution.
