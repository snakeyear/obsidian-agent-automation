---
description: How to ingest and process a new article into the Obsidian vault
---

// turbo-all

# Obsidian Ingestion Workflow

When the user provides a new text, article, or URL, follow these steps to add it to their Obsidian knowledge graph.

1. **Analyze and Extract**: Read the provided text. Determine a concise, descriptive title for the note. Identify the main topic, key concepts (tags/aliases), and which folder it belongs to:
   - `C:\pluslee5070\agentknowledgeinte\Agent knowledge integration\01Project`
   - `C:\pluslee5070\agentknowledgeinte\Agent knowledge integration\02Area`
   - `C:\pluslee5070\agentknowledgeinte\Agent knowledge integration\03Resource`
   - `C:\pluslee5070\agentknowledgeinte\00-Inbox`

2. **Format Note with YAML Frontmatter**: Construct the content with Obsidian YAML at the top:
   ```yaml
   ---
   aliases: [Alias1, Alias2]
   tags: [tag1, tag2]
   date: YYYY-MM-DD
   status: 🪴 seed
   ---
   ```
   Append the summarized/rewritten article text below the YAML.

3. **Write the Markdown File**: Use `write_to_file` to save the formatted text to the appropriate folder path.

4. **Update Bi-directional Links**: Execute the auto-linking script to update the entire vault's cross-links automatically.
   Use `run_command` with `Cwd`: `C:\Anti_md\555`
   ```powershell
   python auto_link.py
   ```

5. **Regenerate MOC Hubs**: Execute the MOC generation script to ensure the newly added note is immediately accessible via the central index maps.
   Use `run_command` with `Cwd`: `C:\Anti_md\555`
   ```powershell
   python make_moc.py
   ```

6. **Notify**: Let the user know the note is ready in Obsidian, stating what tags and aliases were assigned.
