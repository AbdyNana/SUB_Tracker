#!/usr/bin/env python3
"""Assemble the 3 screen HTML files into one clean SPA index.html"""
import re, os

def read(name):
    with open(name, 'r', encoding='utf-8') as f:
        return f.read()

def get_body(html):
    m = re.search(r'<body[^>]*>(.*)</body>', html, re.DOTALL | re.IGNORECASE)
    return m.group(1).strip() if m else html

# --- Read source screens ---
s1 = read('screen_1_dashboard.html')
s2 = read('screen_2_monthly.html')
s3 = read('screen_3_schedule.html')

body1 = get_body(s1)
body2 = get_body(s2)
body3 = get_body(s3)

# --- Patch Screen 1 ---
# Add id to ai input
body1 = body1.replace(
    'placeholder="Type a task or command..." type="text"',
    'id="ai-input" placeholder="Type a task or command..." type="text"'
)
# Add id to tasks aside
body1 = body1.replace(
    '<aside class="w-80 bg-[#F4F7FF] rounded-[40px] p-8 flex flex-col shadow-inner" data-purpose="today-tasks">',
    '<aside id="tasks-container" class="w-80 bg-[#F4F7FF] rounded-[40px] p-8 flex flex-col shadow-inner" data-purpose="today-tasks">'
)
# Add nav-btn to sidebar links in Screen 1
body1 = body1.replace(
    '<div class="flex items-center gap-3 text-indigo-primary font-semibold border-l-4 border-indigo-primary -ml-8 pl-7">',
    '<div class="nav-btn flex items-center gap-3 text-indigo-primary font-semibold border-l-4 border-indigo-primary -ml-8 pl-7 cursor-pointer" data-target="view-monthly">'
)
# Insert Dashboard + Daily Pulse nav items before the existing nav
body1 = body1.replace(
    '<nav class="flex-1 space-y-6">',
    '''<nav class="flex-1 space-y-6">
<div class="nav-btn flex items-center gap-3 text-gray-500 hover:text-indigo-primary cursor-pointer transition-colors -ml-8 pl-7 font-medium" data-target="view-dashboard">
  <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path d="M3 12l2-2m0 0l7-7 7 7M5 10v10a1 1 0 001 1h3m10-11l2 2m-2-2v10a1 1 0 01-1 1h-3m-6 0a1 1 0 001-1v-4a1 1 0 011-1h2a1 1 0 011 1v4a1 1 0 001 1m-6 0h6" stroke-linecap="round" stroke-linejoin="round" stroke-width="2"></path></svg>
  <span class="text-sm">Dashboard</span>
</div>
<div class="nav-btn flex items-center gap-3 text-gray-500 hover:text-indigo-primary cursor-pointer transition-colors -ml-8 pl-7 font-medium" data-target="view-schedule">
  <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24"><path d="M8 7V3m8 4V3m-9 8h10M5 21h14a2 2 0 002-2V7a2 2 0 00-2-2H5a2 2 0 00-2 2v12a2 2 0 002 2z" stroke-linecap="round" stroke-linejoin="round" stroke-width="2"></path></svg>
  <span class="text-sm">Daily Pulse</span>
</div>'''
)

# --- Patch Screen 2 (Monthly) ---
# Replace nav links with nav-btn versions
body2 = body2.replace(
    '<a class="font-manrope text-sm font-semibold tracking-tight text-blue-900 dark:text-blue-100 border-b-2 border-blue-900 dark:border-blue-400 pb-1" href="#">Calendar</a>',
    '<a class="nav-btn font-manrope text-sm font-semibold tracking-tight text-blue-900 border-b-2 border-blue-900 pb-1 cursor-pointer" data-target="view-monthly">Calendar</a>'
)
body2 = body2.replace(
    '<a class="font-manrope text-sm font-semibold tracking-tight text-slate-500 dark:text-slate-400 hover:text-blue-700 dark:hover:text-blue-300" href="#">Tasks</a>',
    '<a class="nav-btn font-manrope text-sm font-semibold tracking-tight text-slate-500 hover:text-blue-700 cursor-pointer" data-target="view-dashboard">Dashboard</a>'
)
body2 = body2.replace(
    '<a class="font-manrope text-sm font-semibold tracking-tight text-slate-500 dark:text-slate-400 hover:text-blue-700 dark:hover:text-blue-300" href="#">Archive</a>',
    '<a class="nav-btn font-manrope text-sm font-semibold tracking-tight text-slate-500 hover:text-blue-700 cursor-pointer" data-target="view-schedule">Daily Pulse</a>'
)

# --- Patch Screen 3 (Schedule) ---
body3 = body3.replace(
    '<a class="flex items-center h-12 transition-all hover:text-[#003461] dark:hover:text-white text-[#515f74] dark:text-slate-400 px-8" href="#">\n<span class="material-symbols-outlined mr-4" data-icon="grid_view">grid_view</span>\n<span class="font-manrope text-sm font-medium">Dashboard</span>\n</a>',
    '<a class="nav-btn flex items-center h-12 transition-all hover:text-[#003461] text-[#515f74] px-8 cursor-pointer" data-target="view-dashboard"><span class="material-symbols-outlined mr-4">grid_view</span><span class="font-manrope text-sm font-medium">Dashboard</span></a>'
)
# Also add a Monthly View link in the schedule sidebar
body3 = body3.replace(
    '<a class="flex items-center h-12 transition-all bg-white dark:bg-slate-800 text-[#003461] dark:text-blue-300 font-bold rounded-l-full ml-4 pl-4" href="#">',
    '<a class="nav-btn flex items-center h-12 transition-all bg-white text-[#003461] font-bold rounded-l-full ml-4 pl-4 cursor-pointer" data-target="view-monthly">'
)

# --- Build final SPA ---
html = f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1.0"/>
  <title>Executive Calendar — Zero Click</title>
  <script src="https://cdn.tailwindcss.com?plugins=forms,container-queries"></script>
  <link href="https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet"/>
  <link href="https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&display=swap" rel="stylesheet"/>
  <script>
    tailwind.config = {{
      darkMode: "class",
      theme: {{
        extend: {{
          colors: {{
            "surface-bright": "#faf8ff", "surface": "#faf8ff", "on-surface": "#131b2e",
            "surface-container-highest": "#dae2fd", "on-secondary": "#ffffff", "tertiary": "#1508ad",
            "secondary-container": "#d5e3fc", "surface-container-low": "#f2f3ff",
            "surface-container-lowest": "#ffffff", "surface-container": "#eaedff",
            "background": "#faf8ff", "outline-variant": "#c2c6d1",
            "on-secondary-container": "#57657a", "tertiary-container": "#3232c1",
            "error": "#ba1a1a", "inverse-primary": "#a3c9ff", "surface-tint": "#27609d",
            "primary-container": "#004b87", "surface-container-high": "#e2e7ff",
            "surface-dim": "#d2d9f4", "primary-fixed-dim": "#a3c9ff",
            "primary": "#003461", "on-surface-variant": "#424750",
            "on-primary": "#ffffff", "outline": "#727781", "secondary": "#515f74",
            "on-tertiary": "#ffffff", "tertiary-fixed-dim": "#c0c1ff",
            "on-tertiary-fixed": "#07006c", "on-primary-container": "#8abcff",
          }},
          fontFamily: {{ "headline": ["Manrope"], "body": ["Inter"], "label": ["Inter"] }},
        }},
      }},
    }}
  </script>
  <style>
    .text-indigo-primary {{ color: #003366; }}
    .bg-indigo-primary {{ background-color: #003366; }}
    .bg-indigo-light {{ background-color: #EEF2FF; }}
    .border-indigo-primary {{ border-color: #003366; }}
    .material-symbols-outlined {{ font-variation-settings: 'FILL' 0,'wght' 400,'GRAD' 0,'opsz' 24; }}
    .font-manrope {{ font-family: 'Manrope', sans-serif; }}
    body {{ font-family: 'Inter', sans-serif; background:#F8FAFD; color:#1E293B; }}
    .view-section {{ display: block; }}
    .view-section.hidden {{ display: none !important; }}
  </style>
</head>
<body class="min-h-screen">

<!-- ================================================================ -->
<!-- VIEW 1: DASHBOARD                                                  -->
<!-- ================================================================ -->
<div id="view-dashboard" class="view-section min-h-screen flex items-center justify-center p-4">
{body1}
</div>

<!-- ================================================================ -->
<!-- VIEW 2: MONTHLY CALENDAR                                            -->
<!-- ================================================================ -->
<div id="view-monthly" class="view-section hidden">
{body2}
</div>

<!-- ================================================================ -->
<!-- VIEW 3: DAILY SCHEDULE                                             -->
<!-- ================================================================ -->
<div id="view-schedule" class="view-section hidden">
{body3}
</div>

<script src="/app.js"></script>
</body>
</html>
"""

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("✅ index.html built successfully!")
print(f"   Size: {len(html):,} bytes")
