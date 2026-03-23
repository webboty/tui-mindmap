---
name: tui-mindmap
description: Render mindmaps as ASCII art in the terminal. Use when displaying hierarchical information in a visual tree structure with tree connectors (├──, └──, │). Supports arbitrary depth - LLMs can dynamically decide branch depth and leaf nodes at runtime.
---

# Tui Mindmap

## Overview

Renders mindmaps and hierarchical data as ASCII art in the terminal. Supports **unlimited depth** - the LLM using this skill can dynamically decide how deep branches go and what leaf nodes exist.

## Quick Start

```bash
python3 scripts/render_mindmap.py --demo
```

## Python API

### Mindmap Class

```python
from render_mindmap import Mindmap, Node
```

**Basic usage (2 levels):**
```python
mm = Mindmap("Title").add("Node", "Child1", "Child2")
mm.print()
```

**Arbitrary depth - use Node directly:**
```python
mm = Mindmap("AI WEALTH DIVIDE")

# 2-level nodes
mm.add("The Problem", "Not rich vs poor", "AI-leveraged vs non")

# 4-level deep branch using Node
mm.add_node(Node("Compounding", [
    Node("Year 1", [Node("2x productive")]),
    Node("Year 2", [Node("5x productive"), Node("Extra insight")])
]))

mm.print()
```

**Output:**
```
AI WEALTH DIVIDE

├── The Problem
│   ├── Not rich vs poor
│   └── AI-leveraged vs non
│
└── Compounding
    ├── Year 1
    │   └── 2x productive
    └── Year 2
        ├── 5x productive
        └── Extra insight
```

## Key Points for LLM

- **Use `Mindmap.add(name, *children)`** for 2-level nodes (parent + direct children)
- **Use `Mindmap.add_node(Node(...))`** with nested `Node` objects for deeper hierarchies
- **Node can nest infinitely** - there is no depth limit
- **Dynamic structure** - decide branching and depth based on the data you're visualizing
- **Returns self** - chain `.add()` calls: `mm.add("A").add("B").add("C")`

### Depth Guidelines for LLM

**Be smart about depth - balance completeness vs readability:**

- **Go deep enough** to capture core concepts and important details
- **Stay shallow** (2-4 levels optimal, more possible but may hurt readability)
- **Avoid deep nesting** (>4 levels) unless the concept genuinely requires it (e.g., taxonomy, hierarchical systems, high information density topics)
- **Prefer breadth over depth** - multiple 2-level branches often better than one 4-level chain
- **Consider the user** - terminal screens are ~24-50 lines, deep trees get hard to scan

**Example - prefer this:**
```
├── Strategy
│   ├── Speed
│   ├── Capital
│   └── Network
└── Tactics
    ├── Tools
    ├── Habits
    └── Communities
```

**Over this:**
```
└── Strategy
    └── Execution
        └── Speed
            └── Competitive advantage
```