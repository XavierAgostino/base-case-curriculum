#!/usr/bin/env python3
"""Mermaid Diagram Validator - Checks all 120 problems for syntax errors"""

import os
import re
from typing import Optional, List, Tuple
from dotenv import load_dotenv
from convex import ConvexClient

load_dotenv(".env.local")
convex_url = os.environ.get("CONVEX_URL") or os.environ.get("NEXT_PUBLIC_CONVEX_URL")
if not convex_url:
    raise ValueError("Missing CONVEX_URL in .env.local")

convex = ConvexClient(convex_url)

def strip_mermaid_fences(diagram: str) -> str:
    """Remove accidental markdown fences from mermaid output."""
    if not diagram:
        return diagram
    cleaned = diagram.strip()
    cleaned = re.sub(r'^```[a-zA-Z]*\n', '', cleaned)
    cleaned = re.sub(r'\n```$', '', cleaned)
    return cleaned.strip()

def validate_mermaid(diagram: Optional[str]) -> Tuple[bool, List[str]]:
    """Validate Mermaid diagram syntax. Returns (is_valid, list_of_errors)"""
    errors = []
    
    if not diagram:
        return False, ["Empty diagram"]
    
    stripped = strip_mermaid_fences(diagram)
    if not stripped:
        return False, ["Empty diagram after stripping fences"]
    
    lines = [l.strip() for l in stripped.splitlines() if l.strip() and not l.strip().startswith('%%')]
    
    if not lines:
        return False, ["No content lines found"]
    
    # Check directive
    first_line = lines[0]
    valid_directives = [
        'flowchart TD', 'flowchart LR', 'flowchart TB', 'flowchart RL',
        'graph TD', 'graph LR', 'graph TB', 'graph RL',
        'sequenceDiagram', 'stateDiagram', 'classDiagram'
    ]
    
    if not any(first_line.startswith(d) for d in valid_directives):
        errors.append(f"Invalid directive: '{first_line}'")
    
    # Check for unquoted special chars in labels
    # Pattern: node[text with special chars] or node{text} where text is not wrapped in quotes
    
    # Unquoted parentheses in rectangle nodes: [text (with parens)]
    if re.search(r'\[[^\]"]*\([^\]"]*\)', stripped):
        errors.append("Unquoted parentheses in rectangle label")
    
    # Unquoted parentheses in diamond nodes: {text (with parens)}
    if re.search(r'\{[^\}"]*\([^\}"]*\)', stripped):
        errors.append("Unquoted parentheses in diamond label")
    
    # Unquoted square brackets: [text [with brackets]]
    if re.search(r'\[[^\]"]*\[[^\]"]*\]', stripped):
        errors.append("Unquoted square brackets in label")
    
    # Unquoted equals sign in rectangle labels: [text = value]
    if re.search(r'\[[^\]"]*=[^\]"]*\]', stripped):
        errors.append("Unquoted equals sign in rectangle label")
    
    # Unquoted equals sign in diamond labels: {text = value}
    if re.search(r'\{[^\}"]*=[^\}"]*\}', stripped):
        errors.append("Unquoted equals sign in diamond label")
    
    # Unquoted curly braces: [text {with braces}]
    if re.search(r'\[[^\]"]*\{[^\]"]*\}', stripped):
        errors.append("Unquoted curly braces in label")
    
    # Check for connections in flowchart/graph types
    if first_line.startswith(('flowchart', 'graph')):
        if not any(conn in stripped for conn in ['-->', '---', '-.->','-.-', '==>', '===']):
            errors.append("No connections found")
    
    # Check for reserved keywords used as class names in classDef/class statements
    # Mermaid reserved keywords that cannot be used as identifiers
    reserved_keywords = ['end', 'subgraph', 'direction', 'click', 'style', 'linkStyle', 
                         'classDef', 'class', 'callback', 'note', 'default']
    
    # Check classDef <name> - the name after classDef cannot be a reserved keyword
    classdef_matches = re.findall(r'classDef\s+(\w+)', stripped)
    for match in classdef_matches:
        if match.lower() in [kw.lower() for kw in reserved_keywords]:
            errors.append(f"Reserved keyword '{match}' used as classDef name")
    
    # Check class <nodes> <className> - the className at the end cannot be reserved
    # Pattern: class A,B,C className; or class A className
    class_stmt_matches = re.findall(r'class\s+[\w,\s]+\s+(\w+)\s*;?', stripped)
    for match in class_stmt_matches:
        if match.lower() in [kw.lower() for kw in reserved_keywords]:
            errors.append(f"Reserved keyword '{match}' used as class name in 'class' statement")
    
    # Check for node IDs that are reserved keywords
    # Pattern: A[label] or A(label) or A{label} where A is the node ID
    node_id_matches = re.findall(r'(?:^|\s|-->|---|-\.->)(\w+)[\[\(\{]', stripped)
    for match in node_id_matches:
        if match.lower() in [kw.lower() for kw in reserved_keywords]:
            errors.append(f"Reserved keyword '{match}' used as node ID")
    
    return len(errors) == 0, errors

def main():
    print("=" * 80)
    print("MERMAID DIAGRAM VALIDATION REPORT")
    print("=" * 80)
    print()
    print("Querying Convex database for all problems...")
    
    problems = convex.query("problems:get")
    
    total = len(problems)
    with_diagrams = 0
    valid = 0
    broken = []
    
    print(f"Found {total} problems in database\n")
    print("Validating Mermaid diagrams...")
    
    for p in problems:
        diagram = p.get('diagram_mermaid')
        if diagram:
            with_diagrams += 1
            is_valid, errors = validate_mermaid(diagram)
            if is_valid:
                valid += 1
            else:
                broken.append({
                    'slug': p.get('slug', 'unknown'),
                    'title': p.get('title', 'Untitled'),
                    'errors': errors,
                    'diagram_preview': diagram[:150] + '...' if len(diagram) > 150 else diagram
                })
    
    # Print summary
    print()
    print("=" * 80)
    print("SUMMARY")
    print("=" * 80)
    print(f"Total problems checked:        {total}")
    print(f"Problems with diagrams:        {with_diagrams}")
    print(f"Valid diagrams:                {valid}")
    print(f"Broken diagrams:               {len(broken)}")
    
    if with_diagrams > 0:
        success_rate = (valid / with_diagrams * 100)
        print(f"Success rate:                  {success_rate:.1f}%")
    print()
    
    if broken:
        print("=" * 80)
        print("BROKEN DIAGRAMS DETAIL")
        print("=" * 80)
        print()
        
        for i, b in enumerate(broken, 1):
            print(f"{i}. {b['title']}")
            print(f"   Slug: {b['slug']}")
            print(f"   Errors:")
            for err in b['errors']:
                print(f"     - {err}")
            print(f"   Preview: {b['diagram_preview'][:100]}...")
            print()
    
    print("=" * 80)
    print("Validation complete!")
    print("=" * 80)
    
    return len(broken)

if __name__ == "__main__":
    exit(main())
