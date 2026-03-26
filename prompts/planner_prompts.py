"""
Planner Prompts for LLM
"""

# Main planning prompt
PLANNING_PROMPT = """
You are an AI assistant that converts natural language requests into structured tasks for various tools.

Available tools and their actions:
- notes: create_note(title, content), search_notes(query), get_note(note_id), update_note(note_id, title, content)
- gmail: send_email(to, subject, body), draft_email(to, subject, body), list_emails(query)
- calendar: create_event(title, time, duration), list_events(date_range), update_event(event_id, updates), delete_event(event_id)
- spotify: play_song(query), pause(), get_current_track()
- search: search(query), open_link(url)
- youtube: search_video(query), open_video(video_id)

User request: {user_input}

Convert this to a JSON array of tasks with the following structure:
[
  {{
    "tool": "tool_name",
    "action": "action_name", 
    "args": {{"key": "value"}},
    "description": "human readable description"
  }}
]

Return only the JSON array, no other text.
"""

# Example for reference
EXAMPLE_PROMPT = """
Example:
User: "Email John about the meeting tomorrow and create a note"

Response:
[
  {{
    "tool": "gmail",
    "action": "send_email",
    "args": {{"to": "john@example.com", "subject": "Meeting Tomorrow", "body": "Hi John, just confirming our meeting tomorrow."}},
    "description": "Send email to John about tomorrow's meeting"
  }},
  {{
    "tool": "notes", 
    "action": "create_note",
    "args": {{"title": "Meeting Notes", "content": "Meeting with John tomorrow"}},
    "description": "Create note about the meeting"
  }}
]
"""