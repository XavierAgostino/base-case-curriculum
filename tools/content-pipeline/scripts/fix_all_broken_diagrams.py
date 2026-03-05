#!/usr/bin/env python3
"""Fix all 11 broken Mermaid diagrams by wrapping special chars in quotes or simplifying labels"""

import os
from dotenv import load_dotenv
from convex import ConvexClient

load_dotenv(".env.local")
convex_url = os.environ.get("CONVEX_URL") or os.environ.get("NEXT_PUBLIC_CONVEX_URL")
convex = ConvexClient(convex_url)

# Fixed diagrams - removed special chars from labels or wrapped in quotes
fixes = {
    "minimum-window-substring": """graph LR
    A[Initialize need and have maps] --> B(Start and end pointers at 0)
    B --> C{"end < len of s"}
    C -- Yes --> D["Expand window: s at end in need? Update have"]
    D --> E{"have == need"}
    E -- Yes --> F["Contract window: s at start in need? Update have"]
    F --> G{"Valid window and smaller than min len"}
    G -- Yes --> H[Update min len and result]
    H --> I[Increment start]
    I --> F
    G -- No --> I[Increment start]
    E -- No --> J[Increment end]
    C -- No --> K[Return result]
    J --> C""",
    
    "sum-without-addition": """flowchart TD
    A[Start] --> B{"b != 0"}
    B -- Yes --> C["carry = a & b"]
    C --> D["a = a ^ b"]
    D --> E["b = carry << 1"]
    E --> B
    B -- No --> F["Return a"]
    F --> G[End]""",
    
    "container-with-most-water": """graph LR
    A[Start] --> B{"Initialize left = 0, right = n-1"}
    B --> C{"Calculate area: height * width"}
    C --> D{"Update maxArea if needed"}
    D --> E{"Move shorter pointer inward"}
    E --> F{"left < right?"}
    F -- Yes --> C
    F -- No --> G[Return maxArea]""",
    
    "longest-substring-without-repeating-characters": """graph LR
    A[Start] --> B{"Initialize window and hash map"}
    B --> C{"Expand window - increment right"}
    C --> D{"Check if char in map"}
    D -- Yes --> E{"Shrink window - increment left"}
    E --> D
    D -- No --> F{"Update max length and map"}
    F --> C
    C --> G{"End of string"}
    G --> H[Return max length]""",
    
    "kth-largest-element": """graph LR
    A[Unsorted Array]
    B[Partition around pivot]
    C{"Is pivot index == k-1?"}
    D[Return pivot value]
    E[Recurse left subarray]
    F[Recurse right subarray]
    A --> B
    B --> C
    C -- Yes --> D
    C -- No, pivot < k-1 --> E
    C -- No, pivot > k-1 --> F""",
    
    "jump-game": """graph LR
    A[Start] --> B{"nums at i + i >= goal"}
    B -- Yes --> C["Update goal to i"]
    B -- No --> D[Continue]
    C --> D
    D --> E{"i == 0"}
    E -- Yes --> F{"goal == 0"}
    E -- No --> G[Decrement i]
    F -- Yes --> H[Return True]
    F -- No --> I[Return False]
    G --> B""",
    
    "combination-sum": """graph TD
    subgraph CombinationSum
        A[Start] --> B{"Choose a candidate?"}
        B -- Yes --> C[Include candidate]
        C --> D{"Sum == Target?"}
        D -- Yes --> E[Add to result]
        D -- No --> F{"Sum > Target?"}
        F -- No --> B
        F -- Yes --> G[Backtrack]
        B -- No --> G
        C --> G
        G --> H[Explore next candidate]
    end""",
    
    "maximum-product-subarray": """graph LR
    A[Start] --> B["Initialize max, min, result to first element"]
    B --> C["Iterate through nums from index 1"]
    C --> D["Store temp_max = max_so_far"]
    D --> E["max_so_far = max of current, max*current, min*current"]
    E --> F["min_so_far = min of current, temp_max*current, min*current"]
    F --> G["result = max of result, max_so_far"]
    G --> H["Increment i"]
    H --> I{"i < len of nums?"}
    I -- Yes --> C
    I -- No --> J[Return result]""",
    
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
    
    "trapping-rain-water": """graph LR
    A[Height Array] --> B{"Iterate through array"}
    B --> C{"Calculate left max height"}
    B --> D{"Calculate right max height"}
    C --> E{"Min of left and right max"}
    D --> E
    E --> F{"Water above current = min_max - current_height"}
    F --> G{"Total water trapped += water above current"}
    G --> H[Return total water trapped]""",
    
    "edit-distance": """flowchart TD
    A[Start] --> B(Initialize Matrix)
    B --> C{"word1 at i == word2 at j"}
    C -->|Yes| D[diag]
    C -->|No| E["min of up, left, diag+1"]
    D --> F(Fill Matrix)
    E --> F
    F --> G["Return Edit Distance"]"""
}

print("Fixing broken Mermaid diagrams...")
print("=" * 80)

problems = convex.query("problems:get")
updated_count = 0

for slug, fixed_diagram in fixes.items():
    print(f"\nUpdating: {slug}")
    
    problem_id = None
    for p in problems:
        if p.get('slug') == slug:
            problem_id = p.get('_id')
            break
    
    if not problem_id:
        print(f"  ERROR: Could not find problem with slug '{slug}'")
        continue
    
    try:
        convex.mutation("problems:updateDiagram", {
            "id": problem_id,
            "diagram_mermaid": fixed_diagram
        })
        print(f"  ✓ Successfully updated diagram")
        updated_count += 1
    except Exception as e:
        print(f"  ✗ Error updating diagram: {e}")

print()
print("=" * 80)
print(f"Updated {updated_count}/{len(fixes)} diagrams")
print("Run validate_mermaid.py to verify all diagrams are now valid.")
print("=" * 80)
