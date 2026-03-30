import os
import re

base_path = r"c:/Users/karakorum traders/OneDrive/Desktop/Pintoo's_Work_File/sample projects/baba website"
index_path = os.path.join(base_path, "index.html")

print(f"Reading from {index_path}")
with open(index_path, "r", encoding="utf-8") as f:
    content = f.read()

# Update Links in the global navigation
def update_links(html):
    html = re.sub(r'href="#"([^>]*><span class="menu-text">Home</span>)', r'href="index.html"\1', html)
    html = re.sub(r'href="#"([^>]*><span class="menu-text">About us</span>)', r'href="about.html"\1', html)
    html = re.sub(r'href="#"([^>]*><span class="menu-text">Services</span>)', r'href="services.html"\1', html)
    html = re.sub(r'href="#"([^>]*><span class="menu-text">Contact Us</span>)', r'href="contact.html"\1', html)
    return html

content = update_links(content)

with open(index_path, "w", encoding="utf-8") as f:
    f.write(content)

# Extract Header and Footer
if '<main id="main"' not in content or '</main> <!-- #main -->' not in content:
    print("Error: Could not find main tags in index.html")
    exit(1)

head_split = content.split('<main id="main" class="clearfix width-100">')
header = head_split[0] + '<main id="main" class="clearfix width-100">\n<div class="fusion-row" style="max-width:100%;">\n<section id="content" class="full-width">\n'

foot_split = head_split[1].split('</main> <!-- #main -->')
footer = '\n</section>\n</div>\n</main> <!-- #main -->' + foot_split[1]

def extract_block(html, class_marker):
    """
    Finds the `<div` that contains `class_marker` and returns the entire block 
    including its matching `</div>`.
    """
    div_starts = [m.start() for m in re.finditer(r'<div\b', html)]
    
    marker_idx = html.find(class_marker)
    if marker_idx == -1:
        print(f"Warning: Could not find '{class_marker}'")
        return ""
        
    start_idx = -1
    for idx in reversed(div_starts):
        if idx <= marker_idx:
            start_idx = idx
            break
            
    if start_idx == -1:
        return ""
        
    open_count = 0
    i = start_idx
    while i < len(html):
        if html[i:i+4] == '<div':
            open_count += 1
            i += 4
        elif html[i:i+6] == '</div>':
            open_count -= 1
            i += 6
            if open_count == 0:
                return html[start_idx:i]
        else:
            i += 1
    return ""


def create_page(filename, title, subtitle, bg_image, body_html):
    html = header
    
    # Hero Section
    html += f"""
    <div class="fusion-fullwidth fullwidth-box fusion-builder-row-3 fusion-flex-container has-pattern-background has-mask-background fusion-parallax-none"
        style="--awb-background-position:center top;--awb-padding-top:140px;--awb-padding-bottom:100px;--awb-min-height:400px;--awb-background-image:linear-gradient(180deg, rgba(255,255,255,0) 0%,hsla(var(--awb-color8-h),var(--awb-color8-s),calc(var(--awb-color8-l) - 5%),calc(var(--awb-color8-a) - 20%)) 100%);--awb-background-size:cover;--awb-flex-wrap:wrap;"
        data-bg="{bg_image}">
        <div class="fusion-builder-row fusion-row fusion-flex-align-items-center fusion-flex-justify-content-center fusion-flex-content-wrap" style="max-width:1372.8px; margin: 0 auto;">
            <div class="fusion-layout-column fusion_builder_column fusion_builder_column_1_1 1_1 fusion-flex-column">
                <div class="fusion-column-wrapper fusion-flex-justify-content-flex-start fusion-content-layout-column">
                    <div class="fusion-title title fusion-title-center" style="--awb-text-color:var(--awb-color1);--awb-margin-bottom:30px;">
                        <h1 class="fusion-title-heading title-heading-center" style="margin:0;line-height:1.4;">{title}</h1>
                    </div>
                    <div class="fusion-text fusion-text-no-margin" style="--awb-content-alignment:center;--awb-font-size:var(--awb-typography2-font-size);--awb-text-color:var(--awb-color1);">
                        <p>{subtitle}</p>
                    </div>
                </div>
            </div>
        </div>
    </div>
    """
    
    html += body_html
    html += footer
    
    out_path = os.path.join(base_path, filename)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(html)
    print(f"Created {out_path}")

print("Extracting blocks...")
# Try to extract the requested sections from index.html content

# about.html components
team_block = extract_block(content, 'fusion-builder-row-8')
values_block_1 = extract_block(content, 'fusion-builder-row-9')
values_block_2 = extract_block(content, 'fusion-builder-row-10')
stats_block = extract_block(content, 'fusion-builder-row-11')
about_body = team_block + "\n" + values_block_1 + "\n" + values_block_2 + "\n" + stats_block

print("Generating about.html...")
create_page("about.html", "About Us", "We are dedicated to bridging the gap between complexity and success.", "https://lightslategray-gnu-406487.hostingersite.com/wp-content/uploads/2026/03/Untitled-design-74-1.webp", about_body)


# services.html components
advisory_cards = extract_block(content, 'fusion-builder-row-4')
process_block = extract_block(content, 'fusion-builder-row-5')
help_banner = extract_block(content, 'fusion-builder-row-7')
services_body = advisory_cards + "\n" + process_block + "\n" + help_banner

print("Generating services.html...")
create_page("services.html", "Our Services", "Tailored Solutions for Every Business Need", "https://lightslategray-gnu-406487.hostingersite.com/wp-content/uploads/2026/03/Untitled-design-74-1.webp", services_body)


# contact.html components
subscribe_form = extract_block(content, 'fusion-builder-row-13')
contact_info = extract_block(content, 'fusion-builder-row-14')

# Wrap them inside a proper fullwidth spacing if necessary, though they already have spacing
contact_body = subscribe_form + "\n" + contact_info

print("Generating contact.html...")
create_page("contact.html", "Contact Us", "We're here to help and answer any questions you might have.", "https://lightslategray-gnu-406487.hostingersite.com/wp-content/uploads/2026/03/Untitled-design-74-1.webp", contact_body)

print("Site generation complete!")
