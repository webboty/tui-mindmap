#!/usr/bin/env python3
"""Render mindmaps in the terminal using ASCII art."""

import sys
from typing import List, Optional, Union
from dataclasses import dataclass, field


@dataclass
class Node:
    name: str
    children: List["Node"] = field(default_factory=list)


class Mindmap:
    """Create and render mindmaps in the terminal."""

    def __init__(self, title: str):
        self.title = title
        self.nodes: List[Node] = []

    def add(self, name: str, *children: str) -> "Mindmap":
        """Add a node with optional children."""
        node = Node(name=name)
        for child in children:
            node.children.append(Node(name=child))
        self.nodes.append(node)
        return self

    def add_node(self, node: Node):
        """Add a Node object directly."""
        self.nodes.append(node)
        return self

    def render(self) -> str:
        """Render the mindmap as ASCII art."""
        lines = [self.title, ""]

        for i, node in enumerate(self.nodes):
            is_last = i == len(self.nodes) - 1
            lines.extend(self._render_node(node, "", is_last))
            if not is_last:
                lines.append("│")

        return "\n".join(lines)

    def _render_node(self, node: Node, prefix: str, is_last: bool) -> List[str]:
        """Render a single node and its children."""
        lines = []

        connector = "└── " if is_last else "├── "
        child_prefix = prefix + ("    " if is_last else "│   ")

        lines.append(prefix + connector + node.name)

        for j, child in enumerate(node.children):
            child_is_last = j == len(node.children) - 1
            lines.extend(self._render_child(child, child_prefix, child_is_last))

        return lines

    def _render_child(self, node: Node, prefix: str, is_last: bool) -> List[str]:
        """Render a child node."""
        lines = []

        connector = "└── " if is_last else "├── "
        next_prefix = prefix + ("    " if is_last else "│   ")

        lines.append(prefix + connector + node.name)

        for j, child in enumerate(node.children):
            child_is_last = j == len(node.children) - 1
            lines.extend(self._render_child(child, next_prefix, child_is_last))

        return lines

    def print(self):
        """Print the mindmap to stdout."""
        print(self.render())


def demo():
    """Demo mindmap matching user's example."""
    mm = Mindmap("AI WEALTH DIVIDE")

    mm.add("The Problem", "Not rich vs poor anymore", "AI-leveraged vs non-leveraged")

    mm.add("Why Different", "Tools are cheap ($20/month)", "Value = user ability")

    mm.add(
        "Compounding Effect",
        "Year 1: 2x productive",
        "Year 2: 5x productive",
        "Year 3: 10x productive",
    )

    mm.add(
        "What Determines Side",
        "Curiosity",
        "Willingness to feel stupid",
        "Bias toward action",
        "Systems thinking",
        "Adaptability",
    )

    mm.add(
        "Societal Impacts",
        'New "unemployable" group',
        "Geographic disruption",
        "Credential collapse",
        "Political anger",
    )

    mm.add(
        "What To Do",
        "Start now (not tomorrow)",
        "Daily AI habit",
        "Go deep (not surface)",
        "Join communities",
        "Apply to high-value work",
        "Teach others",
    )

    mm.print()


if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "--demo":
        demo()
    elif len(sys.argv) > 1:
        # Try to execute as Python code
        exec(open(sys.argv[1]).read())
    else:
        demo()
