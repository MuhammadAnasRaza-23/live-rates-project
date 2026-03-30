import os

html_template = """<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Muhammad - {TITLE}</title>
    <link rel="stylesheet" href="{NAME}.css">
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
</head>
<body>
    <div class="background-elements">
        <div class="glow-orb orb-1"></div>
        <div class="glow-orb orb-2"></div>
        <div class="glow-orb orb-3"></div>
    </div>
    
    <main class="dashboard">
        <header class="header">
            <a href="index.html" class="logo" style="text-decoration:none;">
                <svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <rect x="2" y="10" width="20" height="8" rx="2" fill="var(--ai-primary)" fill-opacity="0.8"/>
                    <path d="M4 10L6 6H18L20 10" fill="var(--ai-secondary)" fill-opacity="0.9"/>
                </svg>
                <h1 style="background: linear-gradient(90deg, #FFFFFF, var(--ai-primary)); -webkit-background-clip: text; -webkit-text-fill-color: transparent;">Muhammad {TITLE}</h1>
            </a>
            <div class="status-indicator" style="background: rgba(74, 222, 128, 0.1); border: 1px solid rgba(74, 222, 128, 0.2); color: #4ADE80;">
                <span class="dot live-dot" style="background-color: #4ADE80; box-shadow: 0 0 8px #4ADE80;"></span>
                <span>Live Updates</span>
            </div>
        </header>
        
        <section class="rates-container" id="rates-container">
            <div class="loading">Loading Live Data...</div>
        </section>
        
        <footer class="footer">
            <p>Live data is simulated for demonstration purposes. <a href="index.html" style="color:var(--text-secondary);">Back to Hub</a></p>
            <p style="margin-top: 0.75rem; color: rgba(148, 163, 184, 0.7);">&copy; 2026 Muhammad Anas Raza</p>
        </footer>
    </main>
    
    <div class="chat-widget" id="chat-widget">
        <button class="chat-toggle" id="chat-toggle">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2v10z"></path>
            </svg>
        </button>
        <div class="chat-window hidden" id="chat-window">
            <div class="chat-header">
                <div class="ai-avatar">AI</div>
                <h3>Muhammad</h3>
                <button class="chat-close" id="chat-close">×</button>
            </div>
            <div class="chat-messages" id="chat-messages">
                <div class="message ai-message">
                    Hello! I am Muhammad. How can I help you analyze the {TITLE} market today?
                </div>
            </div>
            <div class="chat-input-area">
                <input type="text" id="chat-input" placeholder="Ask me anything..." autocomplete="off">
                <button id="chat-send">
                    <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                        <line x1="22" y1="2" x2="11" y2="13"></line>
                        <polygon points="22 2 15 22 11 13 2 9 22 2"></polygon>
                    </svg>
                </button>
            </div>
        </div>
    </div>
    
    <script src="{NAME}.js"></script>
</body>
</html>"""

with open('styles.css', 'r', encoding='utf-8') as f:
    css_template = f.read()

with open('app.js', 'r', encoding='utf-8') as f:
    js_template = f.read()

domains = [
    {"name": "gold", "title": "Gold Rates", "primary": "#A855F7", "secondary": "#3B82F6", "api": "/api/rates/gold", "bg": "#120822"},
    {"name": "stocks", "title": "Global Stocks", "primary": "#10B981", "secondary": "#047857", "api": "/api/rates/stocks", "bg": "#022415"},
    {"name": "oil", "title": "Oil Commodities", "primary": "#F97316", "secondary": "#B45309", "api": "/api/rates/oil", "bg": "#221004"},
    {"name": "estate", "title": "Real Estate", "primary": "#D97706", "secondary": "#92400E", "api": "/api/rates/estate", "bg": "#231301"},
    {"name": "gas", "title": "Gas & Fuel", "primary": "#06B6D4", "secondary": "#0369A1", "api": "/api/rates/gas", "bg": "#021624"}
]

for d in domains:
    html = html_template.replace("{TITLE}", d["title"]).replace("{NAME}", d["name"])
    
    # Modify CSS colors dynamically
    css = css_template
    css = css.replace("--ai-primary: #A855F7;", f"--ai-primary: {d['primary']};")
    css = css.replace("--ai-secondary: #3B82F6;", f"--ai-secondary: {d['secondary']};")
    css = css.replace("--bg-dark: #070F2B;", f"--bg-dark: {d['bg']};")
    
    # Modify JS api URLs and chat payload
    js = js_template
    js = js.replace("const API_URL = '/api/rates';", f"const API_URL = '{d['api']}';")
    js = js.replace("body: JSON.stringify({ message: text })", f"body: JSON.stringify({{ message: text, domain: '{d['name']}' }})")
    
    with open(f"{d['name']}.html", "w", encoding='utf-8') as f:
        f.write(html)
    with open(f"{d['name']}.css", "w", encoding='utf-8') as f:
        f.write(css)
    with open(f"{d['name']}.js", "w", encoding='utf-8') as f:
        f.write(js)

print("Generated all domain files.")
