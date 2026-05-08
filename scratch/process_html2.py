import os

html_file = "/home/mksmmi/Documents/task/Rise at Seven _ Award Winning Search-First Content Marketing Agency.html"
dest_app_dir = "/home/mksmmi/Documents/task/rise-at-seven-clone/src/app"

with open(html_file, 'r', encoding='utf-8') as f:
    html_content = f.read()

# Fix paths
new_path = r"/files/"
html_content = html_content.replace("./Rise at Seven _ Award Winning Search-First Content Marketing Agency_files/", new_path)

# Extract head inner
head_start = html_content.find("<head>")
if head_start == -1:
    head_start = html_content.find("<head")
    head_start = html_content.find(">", head_start)
    
head_end = html_content.find("</head>")
head_inner = html_content[head_start+1:head_end] if head_start != -1 and head_end != -1 else ""

# Extract body inner
body_start = html_content.find("<body")
body_start_close = html_content.find(">", body_start)
body_end = html_content.find("</body>")

body_attributes = html_content[body_start+5:body_start_close] if body_start != -1 else ""
body_inner = html_content[body_start_close+1:body_end] if body_start != -1 and body_end != -1 else html_content

# Clean up grammarly
grammarly_idx = body_inner.find("<grammarly-desktop-integration")
if grammarly_idx != -1:
    body_inner = body_inner[:grammarly_idx]

# Write to text files
with open(os.path.join(dest_app_dir, "head_inner.html"), "w", encoding="utf-8") as f:
    f.write(head_inner)
    
with open(os.path.join(dest_app_dir, "body_inner.html"), "w", encoding="utf-8") as f:
    f.write(body_inner)

# page.tsx
page_tsx_content = f"""
import React from 'react';
import fs from 'fs';
import path from 'path';

export default function Page() {{
  const htmlPath = path.join(process.cwd(), 'src', 'app', 'body_inner.html');
  const htmlContent = fs.readFileSync(htmlPath, 'utf8');
  return (
    <div dangerouslySetInnerHTML={{{{ __html: htmlContent }}}} />
  );
}}
"""

with open(os.path.join(dest_app_dir, "page.tsx"), "w", encoding="utf-8") as f:
    f.write(page_tsx_content)

# layout.tsx
body_attributes = body_attributes.replace('class=', 'className=')

layout_tsx_content = f"""
import type {{ Metadata }} from 'next'
import './globals.css'
import fs from 'fs';
import path from 'path';

export const metadata: Metadata = {{
  title: 'Rise at Seven Clone',
  description: 'A pixel perfect clone',
}}

export default function RootLayout({{
  children,
}}: {{
  children: React.ReactNode
}}) {{
  const headPath = path.join(process.cwd(), 'src', 'app', 'head_inner.html');
  const headContent = fs.readFileSync(headPath, 'utf8');
  
  return (
    <html lang="en">
      <head dangerouslySetInnerHTML={{{{ __html: headContent }}}} />
      <body {body_attributes} suppressHydrationWarning>
        {{children}}
      </body>
    </html>
  )
}}
"""

with open(os.path.join(dest_app_dir, "layout.tsx"), "w", encoding="utf-8") as f:
    f.write(layout_tsx_content)

print("Processed successfully!")
