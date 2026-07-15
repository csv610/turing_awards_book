#!/usr/bin/env python3
"""Standardize section names across all chapters."""
import os
import re

CHAPTERS_DIR = "chapters"

# Patterns to replace: (pattern, replacement)
SECTION_FIXES = [
    # The Problem subtitles
    (r"\\section\{The Problem:[^}]*\}", r"\\section{The Problem}"),
    # Before subtitles
    (r"\\section\{Before:[^}]*\}", r"\\section{Before}"),
    # How It Works subtitles
    (r"\\section\{How It Works:[^}]*\}", r"\\section{How It Works}"),
    # Impact Today subtitles
    (r"\\section\{Impact Today:[^}]*\}", r"\\section{Impact Today}"),
]

def fix_sections():
    for fname in sorted(os.listdir(CHAPTERS_DIR)):
        if not fname.endswith('.tex'):
            continue
        filepath = os.path.join(CHAPTERS_DIR, fname)
        with open(filepath, 'r') as f:
            content = f.read()
        
        original = content
        for pattern, replacement in SECTION_FIXES:
            content = re.sub(pattern, replacement, content)
        
        if content != original:
            with open(filepath, 'w') as f:
                f.write(content)
            print(f"FIXED: {fname}")
        else:
            pass  # no changes needed

if __name__ == "__main__":
    fix_sections()
