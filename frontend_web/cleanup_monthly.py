#!/usr/bin/env python3
"""Remove view-monthly section and Monthly nav button from index.html"""
import re

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

original_len = len(html)

# 1. Remove the entire view-monthly div (from comment to closing </div>)
html = re.sub(
    r'\s*<!-- =+\s*-->\s*<!-- VIEW 2: MONTHLY CALENDAR.*?</div>\s*(?=\s*<!-- =+\s*-->\s*<!-- VIEW 3)',
    '\n\n    ',
    html,
    flags=re.DOTALL
)

# 2. Remove the Monthly button from the floating nav
html = re.sub(
    r'\s*<button onclick="switchToView\(\'view-monthly\'\)"[^>]*>.*?</button>',
    '',
    html,
    flags=re.DOTALL
)

# 3. Remove Monthly from the switchToView JS array in the inline script
html = html.replace("'view-dashboard','view-monthly','view-schedule'", "'view-dashboard','view-schedule'")
html = html.replace('"view-dashboard","view-monthly","view-schedule"', '"view-dashboard","view-schedule"')

# 4. Remove the nav-btn for monthly view in the sidebar
html = re.sub(
    r'<div\s+class="nav-btn[^"]*"[^>]*data-target="view-monthly"[^>]*>.*?</div>',
    '',
    html,
    flags=re.DOTALL
)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print(f"✅ Done! Removed {original_len - len(html):,} bytes")
print(f"   Final size: {len(html):,} bytes")
