import os
import shutil

html_file = "/home/mksmmi/Documents/task/Rise at Seven _ Award Winning Search-First Content Marketing Agency.html"
files_dir = "/home/mksmmi/Documents/task/Rise at Seven _ Award Winning Search-First Content Marketing Agency_files"
dest_app_dir = "/home/mksmmi/Documents/task/rise-at-seven-clone/src/app"
dest_public_dir = "/home/mksmmi/Documents/task/rise-at-seven-clone/public"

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

# Clean up grammarly stuff from end of body if present
grammarly_idx = body_inner.find("<grammarly-desktop-integration")
if grammarly_idx != -1:
    body_inner = body_inner[:grammarly_idx]

# Write page.tsx
page_tsx_content = f"""
import React from 'react';

export default function Page() {{
  return (
    <div dangerouslySetInnerHTML={{{{ __html: `{body_inner.replace('`', '\\`').replace('$', '\\$')}` }}}} />
  );
}}
"""

with open(os.path.join(dest_app_dir, "page.tsx"), "w", encoding="utf-8") as f:
    f.write(page_tsx_content)

# We can render head tags simply by creating a component or modifying layout.tsx
# Let's read layout.tsx and replace its content
layout_path = os.path.join(dest_app_dir, "layout.tsx")

# We will just write a new layout.tsx
layout_tsx_content = f"""
import type {{ Metadata }} from 'next'
import './globals.css'

export const metadata: Metadata = {{
  title: 'Rise at Seven Clone',
  description: 'A pixel perfect clone',
}}

export default function RootLayout({{
  children,
}}: {{
  children: React.ReactNode
}}) {{
  return (
    <html lang="en">
      <head dangerouslySetInnerHTML={{{{ __html: `{head_inner.replace('`', '\\`').replace('$', '\\$')}` }}}} />
      <body {body_attributes} suppressHydrationWarning>
        {{children}}
      </body>
    </html>
  )
}}
"""

# Note: body_attributes contains class="..." etc. React expects className="..."
# Let's fix body attributes for React manually:
# " class="bg-grey-100 | scroll-smooth" data-barba="wrapper" x-data="" x-init="" "
body_attributes = body_attributes.replace('class=', 'className=')

layout_tsx_content = f"""
import type {{ Metadata }} from 'next'
import './globals.css'

export const metadata: Metadata = {{
  title: 'Rise at Seven Clone',
  description: 'A pixel perfect clone',
}}

export default function RootLayout({{
  children,
}}: {{
  children: React.ReactNode
}}) {{
  return (
    <html lang="en">
      <head dangerouslySetInnerHTML={{{{ __html: `{head_inner.replace('`', '\\`').replace('$', '\\$')}` }}}} />
      <body {body_attributes} suppressHydrationWarning>
        {{children}}
      </body>
    </html>
  )
}}
"""

with open(layout_path, "w", encoding="utf-8") as f:
    f.write(layout_tsx_content)

print("Processed successfully!")
