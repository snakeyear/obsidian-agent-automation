import os

target_dir = r"C:\pluslee5070\agentknowledgeinte"
yaml_block = """---
aliases: []
tags: []
date: 2026-03-26
status: 📝 review
---
"""

count = 0
for root, dirs, files in os.walk(target_dir):
    for file in files:
        if file.endswith(".md"):
            filepath = os.path.join(root, file)
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Check if it already has YAML frontmatter
                if not content.startswith("---"):
                    new_content = yaml_block + content
                    with open(filepath, 'w', encoding='utf-8') as f:
                        f.write(new_content)
                    count += 1
            except Exception as e:
                print(f"Error processing {filepath}: {e}")

print(f"Added YAML to {count} files.")
