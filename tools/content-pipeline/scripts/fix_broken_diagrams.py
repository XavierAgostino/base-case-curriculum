#!/usr/bin/env python3
"""Fix the 3 broken Mermaid diagrams by wrapping special chars in quotes"""

import os
from dotenv import load_dotenv
from convex import ConvexClient

load_dotenv(".env.local")
convex_url = os.environ.get("CONVEX_URL") or os.environ.get("NEXT_PUBLIC_CONVEX_URL")
convex = ConvexClient(convex_url)

# Fixed diagrams with special chars wrapped in quotes
fixes = {
    "a-star-search": """graph LR
    subgraph Start
        A[Start Node] --> B(Explore Neighbors)
    end

    subgraph MainLoop
        B --> C{"Evaluate f = g + h"}
        C --> D{"Select Node with Lowest f"}
        D --> E(Check Goal)
        E -- Yes --> F[Goal Found]
        E -- No --> B
    end

    style A fill:#f9f,stroke:#333,stroke-width:2px
    style F fill:#f9f,stroke:#333,stroke-width:2px""",
    
    "redundant-connection": """graph LR
    subgraph "Initial State"
        A[Node A] --> B[Node B]
        C[Node C]
    end
    
    subgraph "After Adding B--C"
        A1[Node A] --> B1[Node B]
        B1 --> C1[Node C]
        C1[Node C]
    end

    subgraph "Cycle Created by C--A"
        A2[Node A] --> B2[Node B]
        B2 --> C2[Node C]
        C2 --> A2
    end

    style A2 fill:#f9f,stroke:#333,stroke-width:2px
    style B2 fill:#f9f,stroke:#333,stroke-width:2px
    style C2 fill:#f9f,stroke:#333,stroke-width:2px"""
}

print("Fixing broken Mermaid diagrams...")
print("=" * 80)

for slug, fixed_diagram in fixes.items():
    print(f"\nUpdating: {slug}")
    
    # Get the problem by slug
    problems = convex.query("problems:get")
    problem_id = None
    
    for p in problems:
        if p.get('slug') == slug:
            problem_id = p.get('_id')
            break
    
    if not problem_id:
        print(f"  ERROR: Could not find problem with slug '{slug}'")
        continue
    
    # Update the diagram
    try:
        convex.mutation("problems:updateDiagram", {
            "id": problem_id,
            "diagram_mermaid": fixed_diagram
        })
        print(f"  ✓ Successfully updated diagram")
    except Exception as e:
        print(f"  ✗ Error updating diagram: {e}")

print()
print("=" * 80)
print("Fix complete! Run validate_mermaid.py to verify.")
print("=" * 80)
