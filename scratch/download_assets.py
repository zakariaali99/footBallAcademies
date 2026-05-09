import os
import requests
import re

def download_font_assets(css_url, target_dir):
    if not os.path.exists(target_dir):
        os.makedirs(target_dir)
    
    headers = {
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36'
    }
    
    response = requests.get(css_url, headers=headers)
    css_content = response.text
    
    # Find all font URLs
    urls = re.findall(r'url\((.*?)\)', css_content)
    for url in urls:
        url = url.strip("'\"")
        filename = url.split("/")[-1]
        print(f"Downloading {filename}...")
        r = requests.get(url, headers=headers)
        with open(os.path.join(target_dir, filename), "wb") as f:
            f.write(r.content)
        # Update CSS content to point to local file
        css_content = css_content.replace(url, filename)
    
    # Save UPDATED CSS
    css_filename = "style.css"
    with open(os.path.join(target_dir, css_filename), "w") as f:
        f.write(css_content)

# Fonts
download_font_assets("https://fonts.googleapis.com/css2?family=Cairo:wght@400;700;800&family=Tajawal:wght@400;500;700&display=swap", "static/fonts")
download_font_assets("https://fonts.googleapis.com/css2?family=Material+Symbols+Outlined:wght,FILL@100..700,0..1&display=swap", "static/fonts/material-symbols")
