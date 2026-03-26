import os

target_dir = r"C:\pluslee5070\agentknowledgeinte"
mocs = {
    "MOC-Projects.md": r"Agent knowledge integration\01Project",
    "MOC-Areas.md": r"Agent knowledge integration\02Area",
    "MOC-Resources.md": r"Agent knowledge integration\03Resource",
    "MOC-Inbox.md": r"00-Inbox"
}

for moc_filename, subpath in mocs.items():
    folder_path = os.path.join(target_dir, subpath)
    if not os.path.exists(folder_path):
        continue
        
    links = []
    for root, dirs, files in os.walk(folder_path):
        for file in files:
            if file.endswith(".md"):
                note_name = file[:-3]
                if note_name != moc_filename[:-3]:
                    links.append(f"- [[{note_name}]]")
    
    if links:
        moc_filepath = os.path.join(target_dir, moc_filename)
        content = f"---\naliases: [{moc_filename[:-3]}]\ntags: [MOC]\ndate: 2026-03-26\nstatus: 🗺️ map\n---\n\n# {moc_filename[:-3]}\n\n"
        content += "\n".join(links)
        
        with open(moc_filepath, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Created {moc_filename} with {len(links)} links.")

# Also create a master MOC
master_content = "---\naliases: [Master MOC]\ntags: [MOC, Index]\ndate: 2026-03-26\nstatus: 🗺️ map\n---\n\n# 總目錄 (Master MOC)\n\n- [[MOC-Projects]]\n- [[MOC-Areas]]\n- [[MOC-Resources]]\n- [[MOC-Inbox]]\n"
with open(os.path.join(target_dir, "000-Master-MOC.md"), 'w', encoding='utf-8') as f:
    f.write(master_content)
print("Created 000-Master-MOC.md.")
