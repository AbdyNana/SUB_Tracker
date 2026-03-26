import re
import os

with open('screen_1_dashboard.html', 'r', encoding='utf-8') as f:
    s1 = f.read()
with open('screen_2_monthly.html', 'r', encoding='utf-8') as f:
    s2 = f.read()
with open('screen_3_schedule.html', 'r', encoding='utf-8') as f:
    s3 = f.read()

def extract_body(html):
    match = re.search(r'<body[^>]*>(.*)</body>', html, re.IGNORECASE | re.DOTALL)
    if match:
        return match.group(1)
    return ""

def extract_head(html):
    match = re.search(r'<head[^>]*>(.*)</head>', html, re.IGNORECASE | re.DOTALL)
    if match:
        return match.group(1)
    return ""

head1 = extract_head(s1)
head2 = extract_head(s2)
head3 = extract_head(s3)

# Combine heads simply, ignoring duplicates if possible, or just taking head3 which has the richest config
combined_head = head1 + "\n" + head2 + "\n" + head3

body1 = extract_body(s1)
body2 = extract_body(s2)
body3 = extract_body(s3)

# Add nav-btn classes and data-targets to buttons/links so app.js can handle them
# Screen 1 -> "Monthly View" -> targets view-monthly
body1 = re.sub(r'(<div class="flex items-center gap-3 text-indigo-primary font-semibold[^>]*>[\s\S]*?<span class="text-sm">Monthly View</span>\s*</div>)', 
               r'\1'.replace('class="', 'class="nav-btn cursor-pointer " data-target="view-monthly" '), body1)

# Add Dashboard button inside Screen 1 (just to have it)
body1 = body1.replace('<nav class="flex-1 space-y-6">', 
                      '<nav class="flex-1 space-y-6">\n<div class="flex items-center gap-3 text-gray-500 hover:text-indigo-primary cursor-pointer transition-colors nav-btn -ml-8 pl-7" data-target="view-dashboard"><span class="material-symbols-outlined text-[20px]">grid_view</span><span class="text-sm">Dashboard</span></div>\n<div class="flex items-center gap-3 text-gray-500 hover:text-indigo-primary cursor-pointer transition-colors nav-btn -ml-8 pl-7" data-target="view-schedule"><span class="material-symbols-outlined text-[20px]">event</span><span class="text-sm">Daily Pulse</span></div>')

# Screen 2 -> has TopNavBar. "Calendar" -> view-monthly, "Dashboard" -> view-dashboard (we should add Dashboard)
body2 = body2.replace('<a class="font-manrope text-sm font-semibold tracking-tight text-blue-900', 
                      '<a href="#" class="nav-btn nav-target-monthly font-manrope text-sm font-semibold tracking-tight text-blue-900')
body2 = body2.replace('href="#">Calendar</a>', 'href="#" data-target="view-monthly">Calendar</a>')

body2 = body2.replace('<div class="hidden md:flex space-x-6">', 
                      '<div class="hidden md:flex space-x-6">\n<a href="#" class="nav-btn text-slate-500 hover:text-blue-700 font-manrope text-sm font-semibold" data-target="view-dashboard">Dashboard</a>\n<a href="#" class="nav-btn text-slate-500 hover:text-blue-700 font-manrope text-sm font-semibold" data-target="view-schedule">Daily Pulse</a>')


# Screen 3 -> has SideNavBar. 
# "Dashboard"
body3 = body3.replace('href="#">\n<span class="material-symbols-outlined mr-4" data-icon="grid_view">grid_view</span>\n<span class="font-manrope text-sm font-medium">Dashboard</span>',
                      'href="#" class="nav-btn" data-target="view-dashboard">\n<span class="material-symbols-outlined mr-4" data-icon="grid_view">grid_view</span>\n<span class="font-manrope text-sm font-medium">Dashboard</span>')

# "Schedule"
body3 = body3.replace('href="#">\n<span class="material-symbols-outlined mr-4" data-icon="event">event</span>\n<span class="font-manrope text-sm font-bold">Schedule</span>',
                      'href="#" class="nav-btn" data-target="view-schedule">\n<span class="material-symbols-outlined mr-4" data-icon="event">event</span>\n<span class="font-manrope text-sm font-bold">Schedule</span>')

# Let's also add Monthly View link to Screen 3
body3 = body3.replace('<a class="flex items-center h-12 transition-all hover:text-[#003461]', 
                      '<a href="#" class="flex items-center h-12 transition-all hover:text-[#003461] nav-btn" data-target="view-monthly"><span class="material-symbols-outlined mr-4" data-icon="calendar_month">calendar_month</span><span class="font-manrope text-sm font-medium">Monthly View</span></a>\n<a class="flex items-center h-12 transition-all hover:text-[#003461]')

# Ensure AI Input retains its ID in view-dashboard
body1 = body1.replace('placeholder="Type a task or command..." type="text"/>', 'id="ai-input" placeholder="Type a task or command..." type="text"/>')
body1 = body1.replace('data-purpose="today-tasks"', 'id="tasks-container"')

# Build the final HTML
final_html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    {combined_head}
</head>
<body class="bg-surface text-on-surface overflow-hidden">
    <!-- View: Dashboard -->
    <div id="view-dashboard" class="view-section w-full h-full">
        {body1}
    </div>

    <!-- View: Monthly -->
    <div id="view-monthly" class="view-section hidden w-full h-full">
        {body2}
    </div>

    <!-- View: Schedule -->
    <div id="view-schedule" class="view-section hidden w-full h-full">
        {body3}
    </div>

    <script src="/app.js"></script>
</body>
</html>
"""

# Now write finally to index.html
with open('index.html', 'w', encoding='utf-8') as f:
    f.write(final_html)

print("index.html stitched successfully!")
