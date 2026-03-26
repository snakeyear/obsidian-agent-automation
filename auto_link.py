import os
import re

target_dir = r"C:\pluslee5070\agentknowledgeinte"

# 1. Collect all note names
note_names = []
for root, dirs, files in os.walk(target_dir):
    for file in files:
        if file.endswith(".md"):
            note_names.append(file[:-3])

# Remove very short names to avoid false positives (e.g., spaces or 1 char)
note_names = [name for name in note_names if len(name.strip()) >= 2]

# Sort by length descending to match longest first
note_names.sort(key=len, reverse=True)

count_modified = 0

def split_and_replace(text, search_term):
    # Match [[link]], ![[image]], [text](url)
    parts = re.split(r'(!?\[\[.*?\]\]|\[.*?\]\(.*?\))', text)
    for i in range(0, len(parts), 2):
        if search_term in parts[i]:
            parts[i] = parts[i].replace(search_term, f"[[{search_term}]]")
    return "".join(parts)

for root, dirs, files in os.walk(target_dir):
    for file in files:
        if file.endswith(".md"):
            filepath = os.path.join(root, file)
            current_note_name = file[:-3]
            
            try:
                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                # Separation of YAML
                yaml_part = ""
                body_part = content
                
                if content.startswith("---"):
                    parts = content.split("---", 2)
                    if len(parts) >= 3:
                        yaml_part = "---" + parts[1] + "---"
                        body_part = parts[2]
                
                original_body = body_part
                
                for name in note_names:
                    # Don't self-link
                    if name == current_note_name:
                        continue
                    
                    if name in body_part:
                        body_part = split_and_replace(body_part, name)
                
                if body_part != original_body:
                    new_content = yaml_part + body_part
                    with open(filepath, 'w', encoding='utf-8') as f:
                        f.write(new_content)
                    count_modified += 1
            except Exception as e:
                print(f"Error processing {filepath}: {e}")

print(f"Added bi-directional links to {count_modified} files.")
